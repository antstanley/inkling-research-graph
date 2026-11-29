"""Build and restore content-addressed SQLite checkpoint chunks."""

from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile

FORMAT = "inkling-citation-checkpoint-v1"
CHUNK_BYTES = 8 * 1024 * 1024
MAX_PART_BYTES = 9_000_000
DIGEST = re.compile(r"[0-9a-f]{64}")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def sqlite_read(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)


def verify_database(db):
    if db.execute("PRAGMA integrity_check").fetchone() != ("ok",):
        raise ValueError("SQLite integrity check failed.")
    if db.execute("PRAGMA foreign_key_check").fetchone() is not None:
        raise ValueError("SQLite citation checkpoint has invalid foreign keys.")


def summary(db):
    counts = dict(db.execute("SELECT state, count(*) FROM works GROUP BY state"))
    counts["summarized"] = db.execute("""
        SELECT count(*) FROM works WHERE state = 'fetched' AND reading_state = 'summarized'
    """).fetchone()[0]
    counts["max_fetched_depth"] = db.execute(
        "SELECT max(depth) FROM works WHERE state = 'fetched'"
    ).fetchone()[0]
    counts["max_queue_depth"] = db.execute(
        "SELECT max(depth) FROM works WHERE state IN ('queued', 'retry')"
    ).fetchone()[0]
    counts["citation_pairs"] = db.execute(
        "SELECT count(*) FROM (SELECT DISTINCT citing, cited FROM citations)"
    ).fetchone()[0]
    counts["source_rows"] = db.execute("SELECT count(*) FROM graph_edges").fetchone()[0]
    return counts


def publish(database, destination, chunk_bytes=CHUNK_BYTES):
    if not 0 < chunk_bytes <= CHUNK_BYTES:
        raise ValueError(f"Chunk size must be between 1 and {CHUNK_BYTES} bytes.")
    with closing(sqlite_read(database)) as db:
        verify_database(db)
        counts = summary(db)
    destination.mkdir(parents=True, exist_ok=True)
    database_hash = hashlib.sha256()
    database_bytes = 0
    parts = []
    with tempfile.TemporaryDirectory(dir=destination, prefix=".staging-") as staging, database.open("rb") as source:
        stage = Path(staging)
        while raw := source.read(chunk_bytes):
            database_hash.update(raw)
            database_bytes += len(raw)
            compressed = subprocess.run(
                ["zstd", "-q", "-15", "-c"], input=raw, capture_output=True, check=True
            ).stdout
            if len(compressed) > MAX_PART_BYTES:
                raise ValueError("A compressed checkpoint part exceeds the publication limit.")
            digest = sha256(compressed)
            name = f"part-{digest}.sqlite.zst"
            target = destination / name
            if target.exists():
                if (target.is_symlink() or target.stat().st_size != len(compressed)
                        or sha256(target.read_bytes()) != digest):
                    raise ValueError(f"Existing checkpoint part is invalid: {name}")
            else:
                part = stage / name
                part.write_bytes(compressed)
                os.replace(part, target)
            parts.append({"path": name, "bytes": len(compressed), "sha256": digest,
                          "raw_bytes": len(raw)})
        manifest = {
            "format": FORMAT,
            "compression": "zstd",
            "database": {"bytes": database_bytes, "sha256": database_hash.hexdigest()},
            "parts": parts,
            "summary": counts,
        }
        manifest_path = stage / "manifest.json"
        manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                                 encoding="utf-8")
        os.replace(manifest_path, destination / "manifest.json")
    return manifest


def read_part(part, root):
    digest = part["sha256"]
    name = part["path"]
    size = part["bytes"]
    raw_size = part["raw_bytes"]
    if (not DIGEST.fullmatch(digest) or name != f"part-{digest}.sqlite.zst"
            or not 0 < size <= MAX_PART_BYTES or not 0 < raw_size <= CHUNK_BYTES):
        raise ValueError("Checkpoint manifest has an invalid part entry.")
    source = root / name
    if source.is_symlink() or source.stat().st_size != size or sha256(source.read_bytes()) != digest:
        raise ValueError(f"Checkpoint part failed its integrity check: {name}")
    with subprocess.Popen(["zstd", "-q", "-d", "-c", str(source)],
                          stdout=subprocess.PIPE) as process:
        raw = process.stdout.read(raw_size + 1)
        if len(raw) != raw_size:
            process.kill()
            raise ValueError(f"Checkpoint part has an invalid decompressed size: {name}")
        if process.wait() != 0:
            raise ValueError(f"Checkpoint part could not be decompressed: {name}")
    return raw


def restore(manifest_path, destination):
    if destination.exists():
        raise FileExistsError(f"Destination already exists: {destination}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest["format"] != FORMAT or manifest["compression"] != "zstd":
        raise ValueError("Unsupported citation checkpoint format.")
    database_hash = hashlib.sha256()
    database_bytes = 0
    with tempfile.TemporaryDirectory(dir=destination.parent) as staging:
        database = Path(staging) / "restored.sqlite"
        with database.open("wb") as output:
            for part in manifest["parts"]:
                raw = read_part(part, manifest_path.parent)
                database_hash.update(raw)
                database_bytes += len(raw)
                output.write(raw)
        expected = manifest["database"]
        if database_bytes != expected["bytes"] or database_hash.hexdigest() != expected["sha256"]:
            raise ValueError("Restored SQLite file does not match the checkpoint manifest.")
        with closing(sqlite_read(database)) as db:
            verify_database(db)
            if summary(db) != manifest["summary"]:
                raise ValueError("Restored SQLite counts do not match the checkpoint manifest.")
        # Expose the verified database atomically and leave any existing destination alone.
        os.link(database, destination)
