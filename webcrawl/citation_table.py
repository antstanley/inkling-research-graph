"""Read citation rows from a TSV file or its lossless gzip parts."""

import csv
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import tempfile

PACK_THRESHOLD = 44 * 1024 * 1024
PART_BYTES = 4 * 1024 * 1024
PART_NAME = re.compile(r"part-\d{5,}-[0-9a-f]{16}\.tsv\.gz")
CITATION_KEY_FIELDS = ("citing_note", "target", "source_locator", "relation")


def manifest_path(table):
    return table.with_suffix("") / "manifest.json"


def publish_artifact(source, destination):
    output = tempfile.NamedTemporaryFile(dir=destination.parent, delete=False)
    temporary = Path(output.name)
    try:
        with output, source.open("rb") as contents:
            shutil.copyfileobj(contents, output)
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)


def publish_table(source, destination, *, part_bytes=PART_BYTES):
    manifest = manifest_path(destination)
    if not manifest.is_file() and source.stat().st_size < PACK_THRESHOLD:
        publish_artifact(source, destination)
        return destination
    with tempfile.TemporaryDirectory(prefix=".citation-parts-", dir=destination.parent) as temporary:
        staged = Path(temporary)
        parts = set(write_citation_parts(source, staged, part_bytes=part_bytes))
        manifest.parent.mkdir(exist_ok=True)
        for part in parts:
            (staged / part).replace(manifest.parent / part)
        (staged / "manifest.json").replace(manifest)
    destination.unlink(missing_ok=True)
    for old in manifest.parent.glob("part-*.tsv.gz"):
        if old.name not in parts:
            old.unlink()
    return manifest


def write_citation_parts(table, directory, *, part_bytes=PART_BYTES):
    directory.mkdir(parents=True, exist_ok=True)
    digest = sha256()
    parts = []
    size = 0

    def write_part(data):
        name = f"part-{len(parts) + 1:05d}-{sha256(data).hexdigest()[:16]}.tsv.gz"
        (directory / name).write_bytes(gzip.compress(data, mtime=0))
        parts.append(name)

    block = bytearray()
    with table.open("rb") as source:
        for line in source:
            if block and len(block) + len(line) > part_bytes:
                write_part(block)
                block.clear()
            block.extend(line)
            digest.update(line)
            size += len(line)
    if block:
        write_part(block)
    manifest = {
        "format": "Ordered gzip parts of one UTF-8 TSV file",
        "original_file": table.name,
        "original_bytes": size,
        "original_sha256": digest.hexdigest(),
        "parts": parts,
    }
    (directory / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return parts


def citation_lines(table):
    if table.is_file():
        with table.open(encoding="utf-8", newline="") as source:
            yield from source
        return

    manifest = manifest_path(table)
    content = json.loads(manifest.read_text(encoding="utf-8"))
    digest = sha256()
    size = 0
    for name in content["parts"]:
        if not PART_NAME.fullmatch(name):
            raise ValueError(f"Unexpected citation part name in {manifest}")
        with gzip.open(manifest.parent / name, "rb") as source:
            for line in source:
                digest.update(line)
                size += len(line)
                yield line.decode("utf-8")
    if size != content["original_bytes"] or digest.hexdigest() != content["original_sha256"]:
        raise ValueError(f"Citation table bytes do not match {manifest}")


def citation_rows(table):
    return csv.DictReader(citation_lines(table), delimiter="\t")


def citation_key(row):
    return tuple(row.get(field, "") for field in CITATION_KEY_FIELDS)


def citation_exclusions(path):
    if not (path.is_file() or manifest_path(path).is_file()):
        return set()
    return {citation_key(row) for row in citation_rows(path)}
