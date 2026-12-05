"""Persist an OpenAlex outgoing-citation crawl in SQLite."""

import argparse
from collections import defaultdict, deque
from contextlib import closing
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, quote, unquote, urlencode, urlsplit
from urllib.request import Request, urlopen

API = "https://api.openalex.org/works/"
WORK = re.compile(r"W[0-9]+")
ARXIV = re.compile(r"\d{4}\.\d{4,5}(?:v\d+)?")
ARXIV_DOI_PREFIX = "doi:10.48550/arXiv."
DOI = re.compile(r"10\.\d{4,9}/\S+", re.IGNORECASE)
INLINE_ARXIV = re.compile(r"\barxiv:\s*(\d{4}\.\d{4,5}(?:v\d+)?)\b", re.IGNORECASE)
MIN_FREE = 512 * 1024 * 1024
METADATA_FIELDS = ("id", "doi", "title", "display_name", "publication_year",
                   "referenced_works_count", "open_access",
                   "best_oa_location", "primary_location")
FETCH_FIELDS = METADATA_FIELDS + ("referenced_works",)
LOCATION_FIELDS = ("is_oa", "landing_page_url", "pdf_url", "license", "version")


def lookup(value):
    if value.startswith(("http://", "https://")):
        locator = urlsplit(value)
        if locator.hostname in ("arxiv.org", "www.arxiv.org", "export.arxiv.org"):
            value = locator.path.split("/")[-1].removesuffix(".pdf")
        elif locator.hostname in ("doi.org", "dx.doi.org"):
            value = unquote(locator.path.lstrip("/"))
        elif locator.hostname == "link.springer.com":
            value = re.sub(r"^/(article|chapter|book|content/pdf)/", "",
                           unquote(locator.path)).removesuffix(".pdf")
        elif locator.hostname == "dl.acm.org":
            value = re.sub(r"^/doi/(?:abs/|pdf/|full/)?", "", unquote(locator.path))
    value = value.removeprefix("doi:")
    if ARXIV.fullmatch(value):
        return ARXIV_DOI_PREFIX + value.split("v")[0]
    if value.lower().startswith("10.48550/arxiv."):
        arxiv = value[len("10.48550/arxiv."):]
        if ARXIV.fullmatch(arxiv):
            return lookup(arxiv)
    if DOI.fullmatch(value):
        return "doi:" + value.lower()
    return work_id(value)


def work_id(url):
    value = url.removeprefix("https://openalex.org/")
    if not WORK.fullmatch(value):
        raise ValueError(f"Invalid OpenAlex work ID: {url!r}")
    return value


def connect(path):
    db = sqlite3.connect(path, timeout=30)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript("""
        CREATE TABLE IF NOT EXISTS works (
            id TEXT PRIMARY KEY,
            depth INTEGER NOT NULL,
            state TEXT NOT NULL DEFAULT 'queued',
            attempts INTEGER NOT NULL DEFAULT 0,
            retry_at REAL NOT NULL DEFAULT 0,
            error TEXT,
            canonical_id TEXT REFERENCES works(id),
            metadata TEXT,
            fetched_at TEXT,
            reading_state TEXT NOT NULL DEFAULT 'unread',
            reading_evidence TEXT
        );
        CREATE TABLE IF NOT EXISTS seeds (
            work_id TEXT NOT NULL REFERENCES works(id),
            evidence TEXT NOT NULL,
            PRIMARY KEY (work_id, evidence)
        );
        CREATE TABLE IF NOT EXISTS sources (
            id INTEGER PRIMARY KEY,
            url TEXT NOT NULL UNIQUE
        );
        CREATE TABLE IF NOT EXISTS work_evidence (
            work_id TEXT NOT NULL REFERENCES works(id),
            source_id INTEGER NOT NULL REFERENCES sources(id),
            PRIMARY KEY (work_id, source_id)
        );
        CREATE TABLE IF NOT EXISTS work_flags (
            work_id TEXT NOT NULL REFERENCES works(id),
            evidence TEXT NOT NULL,
            reason TEXT NOT NULL,
            PRIMARY KEY (work_id, evidence)
        );
        CREATE TABLE IF NOT EXISTS citations (
            citing TEXT NOT NULL REFERENCES works(id),
            cited TEXT NOT NULL REFERENCES works(id),
            source_id INTEGER NOT NULL REFERENCES sources(id),
            PRIMARY KEY (citing, cited, source_id)
        );
        CREATE VIEW IF NOT EXISTS citation_evidence AS
            SELECT citing, cited, url AS source_locator,
                CASE WHEN url LIKE 'https://api.openalex.org/works%' THEN 'secondary_index'
                     ELSE 'source_document' END AS evidence_type
            FROM citations JOIN sources ON source_id = sources.id;
        CREATE TABLE IF NOT EXISTS skipped_in_batch (
            work_id TEXT PRIMARY KEY REFERENCES works(id),
            evidence TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS crawl_pauses (
            scope TEXT PRIMARY KEY,
            resume_at REAL NOT NULL,
            reason TEXT NOT NULL,
            evidence TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS graph_edges (
            citing_note TEXT NOT NULL,
            target TEXT NOT NULL,
            source_locator TEXT NOT NULL,
            relation TEXT NOT NULL,
            source_depth INTEGER,
            cited_work TEXT REFERENCES works(id),
            state TEXT NOT NULL,
            PRIMARY KEY (citing_note, target, source_locator, relation)
        );
        CREATE TABLE IF NOT EXISTS note_links (
            path TEXT PRIMARY KEY,
            resource TEXT NOT NULL,
            work_id TEXT NOT NULL REFERENCES works(id)
        );
        CREATE INDEX IF NOT EXISTS work_queue_ready
            ON works (depth, id, retry_at) WHERE state IN ('queued', 'retry');
        CREATE INDEX IF NOT EXISTS aliases ON works(canonical_id);
    """)
    return db


def add_work(db, key, depth):
    db.execute("""
        INSERT INTO works (id, depth) VALUES (?, ?)
        ON CONFLICT(id) DO UPDATE SET depth = excluded.depth
        WHERE excluded.depth < works.depth
    """, (key, depth))


def propagate_depths(db):
    # Recompute downward after adding seeds or resolving an alias to a known work.
    while True:
        changed = db.execute("""
            WITH proposals AS (
                SELECT cited AS id, depth + 1 AS depth
                FROM citations JOIN works ON id = citing
                UNION ALL
                SELECT canonical_id, depth FROM works WHERE canonical_id IS NOT NULL
                UNION ALL
                SELECT alias.id, canonical.depth FROM works AS alias
                JOIN works AS canonical ON canonical.id = alias.canonical_id
            ), minimums AS (
                SELECT id, min(depth) AS depth FROM proposals GROUP BY id
            )
            UPDATE works SET depth = minimums.depth
            FROM minimums WHERE works.id = minimums.id AND minimums.depth < works.depth
        """).rowcount
        # SQLite does not supply rowcount for a statement starting with WITH.
        if changed <= 0 and db.execute("SELECT changes()").fetchone()[0] == 0:
            return


def seed(db, values, evidence):
    with db:
        for value in values:
            key = lookup(value)
            add_work(db, key, 1)
            db.execute("INSERT OR IGNORE INTO seeds VALUES (?, ?)", (key, evidence))
        propagate_depths(db)


def note_resource(path):
    with path.open() as note:
        if note.readline().strip() != "---":
            return None
        for line in note:
            if line.strip() == "---":
                break
            if line.startswith("resource:"):
                return line.split(":", 1)[1].strip().strip("\"'")
    return None


def graph_locator(locator):
    # GitHub repository landing pages and pinned repository views are one node.
    return re.sub(r"^(https://github\.com/[^/]+/[^/]+)/tree/[^/]+/?$", r"\1",
                  locator.rstrip("/"))


def academic_id(locator):
    try:
        return lookup(locator)
    except ValueError:
        cited = INLINE_ARXIV.search(locator)
        return lookup(cited.group(1)) if cited else None


def link_alias(db, row, key):
    # A DOI can be bound to a verified primary source explicitly. Read the
    # current binding because a lookup may have started before that correction.
    if db.execute("""
        SELECT 1 FROM works AS alias
        JOIN works AS primary_work ON primary_work.id = alias.canonical_id
        WHERE alias.id = ? AND primary_work.state = 'source_only'
          AND primary_work.id != ?
    """, (row["id"], key)).fetchone():
        return
    if row["reading_state"] != "unread":
        db.execute("""
            UPDATE works SET reading_state = ?, reading_evidence = ?
            WHERE id = ? AND reading_state = 'unread'
        """, (row["reading_state"], row["reading_evidence"], key))
    db.execute("""
        UPDATE works SET canonical_id = ?, state = 'resolved', error = NULL,
            retry_at = 0 WHERE id = ?
    """, (key, row["id"]))


def link_known_dois(db):
    for row in db.execute("""
        SELECT id, json_extract(metadata, '$.doi') AS doi FROM works
        WHERE state = 'fetched' AND json_extract(metadata, '$.doi') IS NOT NULL
    """):
        alias = academic_id(row["doi"])
        if alias and alias != row["id"]:
            matching = db.execute("""
                SELECT * FROM works WHERE id = ? AND state IN ('queued', 'retry', 'unavailable')
            """, (alias,)).fetchone()
            if matching:
                link_alias(db, matching, row["id"])


def import_graph(db, filename, root, seeds):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "webcrawl"))
    from citation_table import citation_rows

    def edge_key(edge):
        return (edge["citing_note"], edge["target"], edge["source_locator"], edge["relation"])

    exclusions = {
        edge_key(edge)
        for edge in citation_rows(Path(__file__).with_name("excluded-citations.tsv"))
    }
    resources = {
        path.relative_to(root).as_posix(): value
        for path in (root / "notes").rglob("*.md")
        if (value := note_resource(path))
    }
    edges = list(citation_rows(filename))
    source_editions = {
        row["id"]: row["reading_evidence"]
        for row in db.execute("SELECT id, reading_evidence FROM works WHERE state = 'source_only'")
    }
    source_notes = {path: key for key, path in source_editions.items() if path in resources}
    reviewed = {}
    reviewed_resources = {}
    for row in db.execute("""
        SELECT reading_evidence AS path, min(id) AS id FROM works
        WHERE state = 'fetched' AND reading_state = 'summarized'
        GROUP BY reading_evidence HAVING count(*) = 1 ORDER BY reading_evidence
    """):
        path = row["path"]
        if path in resources:
            reviewed[path] = row["id"]
            resource = resources[path]
            existing = reviewed_resources.get(resource, row["id"])
            reviewed_resources[resource] = row["id"] if existing == row["id"] else None

    def graph_work_id(locator):
        return locator if locator in source_editions else academic_id(locator)

    def normalized(locator):
        resource = resources.get(locator, locator)
        return (source_notes.get(locator) or graph_work_id(resource) or reviewed.get(locator) or
                reviewed_resources.get(resource) or graph_locator(resource))

    outgoing = defaultdict(list)
    for edge in edges:
        if edge_key(edge) not in exclusions:
            outgoing[normalized(edge["citing_note"])].append(normalized(edge["target"]))

    # Walk documented links from the original web seeds and known indexed work paths.
    depths = {normalized(value): 0 for value in seeds}
    for node in outgoing:
        if not graph_work_id(node):
            continue
        row = db.execute("""
            SELECT depth FROM works WHERE id = ? AND NOT EXISTS (
                SELECT 1 FROM work_flags WHERE work_id = coalesce(canonical_id, id)
            )
        """, (node,)).fetchone()
        if row:
            depths[node] = min(depths.get(node, row["depth"]), row["depth"])
    for row in db.execute("""
        SELECT depth, json_extract(metadata, '$.doi') AS doi FROM works
        WHERE state = 'fetched' AND json_extract(metadata, '$.doi') IS NOT NULL
          AND NOT EXISTS (SELECT 1 FROM work_flags WHERE work_id = works.id)
    """):
        node = academic_id(row["doi"])
        if node in outgoing:
            depths[node] = min(depths.get(node, row["depth"]), row["depth"])

    queue = deque(depths)
    while queue:
        citing = queue.popleft()
        for cited in outgoing[citing]:
            depth = depths[citing] + 1
            if depth < depths.get(cited, float("inf")):
                depths[cited] = depth
                queue.append(cited)

    with db:
        for citing, target, evidence, relation in sorted(exclusions):
            db.execute("""
                UPDATE graph_edges SET state = 'suppressed', cited_work = NULL
                WHERE citing_note = ? AND target = ? AND source_locator = ? AND relation = ?
            """, (citing, target, evidence, relation))
            db.execute("""
                DELETE FROM citations WHERE citing = ? AND cited = ?
                AND source_id = (SELECT id FROM sources WHERE url = ?)
            """, (graph_work_id(normalized(citing)), graph_work_id(normalized(target)), evidence))

        for path, resource in resources.items():
            key = graph_work_id(normalized(path))
            if key is None or key not in depths:
                continue
            add_work(db, key, depths[key])
            db.execute("INSERT OR REPLACE INTO note_links VALUES (?, ?, ?)",
                       (path, resource, key))
            db.execute("""
                UPDATE works SET reading_state = 'summarized', reading_evidence = ?
                WHERE id = coalesce((SELECT canonical_id FROM works WHERE id = ?), ?)
                  AND reading_state != 'summarized'
                  AND NOT EXISTS (SELECT 1 FROM work_flags WHERE work_id = works.id)
            """, (path, key, key))

        for edge in edges:
            citing, target, evidence, relation = edge_key(edge)
            depth = depths.get(normalized(citing))
            cited_id = graph_work_id(normalized(target))
            state = "external" if target.startswith(("https://", "http://", "notes/")) else "unresolved"
            if (citing, target, evidence, relation) in exclusions:
                cited_id = None
                state = "suppressed"
            elif cited_id and depth is not None:
                add_work(db, cited_id, depth + 1)
                state = "enqueued"
                citing_id = graph_work_id(normalized(citing))
                if citing_id:
                    add_work(db, citing_id, depth)
                    db.execute("INSERT OR IGNORE INTO sources (url) VALUES (?)", (evidence,))
                    db.execute("""
                        INSERT OR IGNORE INTO citations (citing, cited, source_id)
                        SELECT ?, ?, id FROM sources WHERE url = ?
                    """, (citing_id, cited_id, evidence))
            elif cited_id:
                cited_id = None
                state = "unreachable"
            db.execute("""
                INSERT OR REPLACE INTO graph_edges VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (citing, target, evidence, relation, depth, cited_id, state))
        link_known_dois(db)
        propagate_depths(db)

    print(f"Imported {len(edges)} source citation rows.")


def project_metadata(data):
    metadata = {field: data[field] for field in METADATA_FIELDS if field in data}
    for field in ("best_oa_location", "primary_location"):
        location = metadata.get(field)
        if isinstance(location, dict):
            metadata[field] = {name: location[name] for name in LOCATION_FIELDS
                               if name in location}
    return metadata


def ingest(db, row, data, evidence=None, *, defer_depths=False):
    key = work_id(data["id"])
    alias = academic_id(data.get("doi") or "")
    if row["id"].startswith(ARXIV_DOI_PREFIX) and alias != row["id"]:
        raise ValueError("OpenAlex returned a different canonical DOI for the arXiv work.")
    references = {work_id(url) for url in data["referenced_works"]}
    metadata = project_metadata(data)
    if WORK.fullmatch(row["id"]) and row["id"] != key:
        # OpenAlex may redirect obsolete identifiers after merging records.
        references.discard(row["id"])
    previous = db.execute("SELECT depth FROM works WHERE id = ?", (key,)).fetchone()
    source_depth = min(row["depth"], previous["depth"]) if previous else row["depth"]
    shorter_path = previous is not None and previous["depth"] != row["depth"]
    add_work(db, key, row["depth"])
    db.execute("""
        UPDATE works SET state = 'fetched', metadata = ?, fetched_at = ?,
            error = NULL, retry_at = 0, canonical_id = NULL WHERE id = ?
    """, (json.dumps(metadata), datetime.now(timezone.utc).isoformat(), key))
    if key != row["id"]:
        link_alias(db, row, key)
    evidence = evidence or API + row["id"]
    db.execute("INSERT OR IGNORE INTO sources (url) VALUES (?)", (evidence,))
    source_id = db.execute("SELECT id FROM sources WHERE url = ?", (evidence,)).fetchone()[0]
    db.execute("INSERT OR IGNORE INTO work_evidence VALUES (?, ?)", (key, source_id))
    if alias and alias != row["id"]:
        matching = db.execute("""
            SELECT * FROM works WHERE id = ? AND state IN ('queued', 'retry', 'unavailable')
        """, (alias,)).fetchone()
        if matching:
            link_alias(db, matching, key)
            shorter_path |= matching["depth"] != source_depth
    for reference in sorted(references):
        prior = db.execute("""
            SELECT depth, canonical_id,
                EXISTS(SELECT 1 FROM citations WHERE citing = id) AS has_citations
            FROM works WHERE id = ?
        """, (reference,)).fetchone()
        if prior and prior["depth"] > source_depth + 1:
            shorter_path |= bool(prior["canonical_id"]) or bool(prior["has_citations"])
        add_work(db, reference, source_depth + 1)
        db.execute("INSERT OR IGNORE INTO citations VALUES (?, ?, ?)",
                   (key, reference, source_id))
    if shorter_path and not defer_depths:
        propagate_depths(db)
    return shorter_path


def has_capacity(db):
    path = db.execute("PRAGMA database_list").fetchone()["file"]
    return shutil.disk_usage(Path(path).parent or Path.cwd()).free >= MIN_FREE


def utc_time(timestamp):
    return datetime.fromtimestamp(timestamp, timezone.utc).isoformat()


def record_pause(db, scope, resume_at, reason, evidence):
    db.execute("""
        INSERT INTO crawl_pauses VALUES (?, ?, ?, ?)
        ON CONFLICT(scope) DO UPDATE SET resume_at = excluded.resume_at,
            reason = excluded.reason, evidence = excluded.evidence
        WHERE excluded.resume_at >= crawl_pauses.resume_at
    """, (scope, resume_at, reason, evidence))


def active_pause(db, scope):
    return db.execute("""
        SELECT resume_at, reason FROM crawl_pauses WHERE resume_at > ? AND scope IN ('all', ?)
        ORDER BY resume_at DESC LIMIT 1
    """, (time.time(), scope)).fetchone()


def batch_url(db, depth, limit, kind, batches):
    pause = active_pause(db, "batch")
    if pause:
        print(f"Crawl paused until {utc_time(pause['resume_at'])}: {pause['reason']}",
              file=sys.stderr)
        return
    if not has_capacity(db):
        raise SystemExit("Crawl paused because the database volume has under 512 MiB free.")
    ids = [row[0] for row in db.execute("""
        SELECT id FROM works INDEXED BY work_queue_ready
        WHERE state IN ('queued', 'retry') AND depth <= ?
        AND retry_at <= ? AND id LIKE ?
        AND id NOT IN (SELECT work_id FROM skipped_in_batch)
        ORDER BY depth, id LIMIT ?
    """, (depth, time.time(), "doi:%" if kind == "doi" else "W%", limit * batches))]
    if kind == "doi":
        ids = [key.removeprefix("doi:") for key in ids]
    fields = FETCH_FIELDS + ("locations",) if kind == "doi" else FETCH_FIELDS
    for start in range(0, len(ids), limit):
        filters = {
            "per_page": limit,
            "filter": kind + ":" + "|".join(ids[start:start + limit]),
            "select": ",".join(fields),
        }
        print(f"{API.rstrip('/')}?{urlencode(filters)}")


def import_batch(db, records, evidence):
    evidence_url = urlsplit(evidence)
    query = parse_qs(evidence_url.query)
    if (evidence_url.scheme, evidence_url.netloc, evidence_url.path) != (
        "https", "api.openalex.org", "/works"
    ) or query.keys() - {"per_page", "filter", "select"}:
        raise ValueError("Batch evidence must be an OpenAlex works URL without credentials.")
    filters = query.get("filter", [""])[0]
    kind, _, values = filters.partition(":")
    if kind not in ("openalex", "doi") or not values:
        raise ValueError("Batch evidence must include the OpenAlex work ID or DOI filter.")
    requested = {lookup(key) for key in values.split("|")}
    matches = defaultdict(list)
    for record in records:
        if kind == "openalex":
            key = work_id(record["id"])
            if key not in requested:
                raise ValueError("Batch response includes works outside the URL filter.")
            matches[key].append(record)
        else:
            canonical_doi = academic_id(record.get("doi") or "")
            locators = [record.get("doi")]
            for location in record.get("locations") or []:
                if location:
                    locators.extend(location.get(field) for field in ("doi", "landing_page_url"))
            identifiers = {academic_id(locator) for locator in locators if locator}
            for key in requested & identifiers:
                if key.startswith(ARXIV_DOI_PREFIX) and key != canonical_doi:
                    continue
                matches[key].append(record)

    received = set()
    shorter_path = False
    with db:
        db.execute("BEGIN IMMEDIATE")
        for key, candidates in sorted(matches.items()):
            if len({record["id"] for record in candidates}) != 1:
                continue
            row = db.execute("SELECT * FROM works WHERE id = ?", (key,)).fetchone()
            if row is None:
                raise ValueError(f"Batch work is not in the queue: {key}")
            shorter_path |= ingest(db, row, candidates[0], evidence, defer_depths=True)
            received.add(key)
        db.executemany("INSERT OR REPLACE INTO skipped_in_batch VALUES (?, ?)",
                       ((key, evidence) for key in sorted(requested - received)))
        if shorter_path:
            # The final fixed-point pass includes every citation and alias in the batch.
            propagate_depths(db)
    print(f"Imported {len(received)} identifiers. {len(requested - received)} "
          "IDs need individual lookup.")


def fetch(key, api_key):
    url = API + quote(key, safe=":/")
    headers = {"User-Agent": "academic-citation-crawl/1.0"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    request = Request(url, headers=headers)
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def retry_delay(attempt, retry_after):
    if retry_after:
        try:
            return max(1, float(retry_after))
        except ValueError:
            try:
                return max(1, parsedate_to_datetime(retry_after).timestamp() - time.time())
            except (ValueError, TypeError):
                pass
    return min(86400, 30 * 2 ** min(12, attempt - 1))


def run(db, depth, limit):
    api_key = os.environ.get("OPENALEX_API_KEY")
    fetched = 0
    attempted = 0
    next_request = 0
    while limit is None or attempted < limit:
        pause = active_pause(db, "singleton")
        if pause:
            print(f"Crawl paused until {utc_time(pause['resume_at'])}: {pause['reason']}")
            break
        if not has_capacity(db):
            print("Crawl paused because the database volume has under 512 MiB free.")
            break
        row = db.execute("""
            SELECT * FROM works INDEXED BY work_queue_ready
            WHERE state IN ('queued', 'retry') AND depth <= ?
                AND retry_at <= ? ORDER BY depth, id LIMIT 1
        """, (depth, time.time())).fetchone()
        if row is None:
            break
        time.sleep(max(0, next_request - time.monotonic()))
        next_request = time.monotonic() + 0.25
        with db:
            db.execute("UPDATE works SET attempts = attempts + 1 WHERE id = ?", (row["id"],))
        attempted += 1
        retry_after = None
        rate_limited = False
        stop = False
        try:
            data = fetch(row["id"], api_key)
            with db:
                ingest(db, row, data)
            fetched += 1
            continue
        except HTTPError as error:
            detail = f"HTTP {error.code}"
            state = "unavailable" if error.code in (404, 410) else "retry"
            retry_after = error.headers.get("Retry-After")
            if error.code == 429:
                rate_limited = True
                try:
                    payload = json.loads(error.read(16_384))
                except ValueError:
                    payload = {}
                if isinstance(payload, dict) and payload.get("reason") == "daily_budget":
                    detail = "HTTP 429 (OpenAlex daily budget exhausted)"
                    retry_after = retry_after or error.headers.get("X-RateLimit-Reset")
                    retry_after = retry_after or str(86_400 - time.time() % 86_400)
            stop = error.code in (401, 403, 429) or error.code >= 500
        except (URLError, TimeoutError, ValueError, KeyError, TypeError) as error:
            detail = type(error).__name__
            state = "retry"
            stop = True
        when = time.time() + retry_delay(row["attempts"] + 1, retry_after)
        with db:
            db.execute("UPDATE works SET state = ?, error = ?, retry_at = ? WHERE id = ?",
                       (state, detail, when, row["id"]))
            if rate_limited:
                record_pause(db, "all", when, detail, API + row["id"])
        if stop:
            print(f"Stopped after {row['id']} returned {detail}. The queue is saved.")
            break
    print(f"Attempted {attempted}, fetched {fetched}.")


def status(db):
    for row in db.execute("""
        SELECT state, reading_state, count(*) AS total, min(depth) AS min_depth,
            max(depth) AS max_depth
        FROM works GROUP BY state, reading_state ORDER BY state, reading_state
    """):
        print(json.dumps(dict(row)))
    print("Citation edges:", db.execute("""
        SELECT count(*) FROM (SELECT DISTINCT citing, cited FROM citations)
    """).fetchone()[0])
    print("Works needing an individual lookup:",
          db.execute("SELECT count(*) FROM skipped_in_batch JOIN works ON id = work_id "
                     "WHERE state IN ('queued', 'retry')").fetchone()[0])
    print("Flagged work records:",
          db.execute("SELECT count(DISTINCT work_id) FROM work_flags").fetchone()[0])
    for row in db.execute("SELECT * FROM crawl_pauses ORDER BY scope"):
        pause = dict(row)
        pause["resume_at"] = utc_time(pause["resume_at"])
        print(json.dumps(pause))
    print("Source citation rows:")
    for row in db.execute("""
        SELECT state, count(*) AS total FROM graph_edges GROUP BY state ORDER BY state
    """):
        print(json.dumps(dict(row)))
    print("Queue by depth:")
    for row in db.execute("""
        SELECT depth, state, count(*) AS total FROM works
        WHERE state IN ('queued', 'retry', 'unavailable')
        GROUP BY depth, state ORDER BY depth, state
    """):
        print(json.dumps(dict(row)))
    for row in db.execute("""
        SELECT seeds.work_id, evidence, state, canonical_id, error
        FROM seeds JOIN works ON id = seeds.work_id ORDER BY seeds.work_id
    """):
        print(json.dumps(dict(row)))


def save_snapshot(db, filename, compact, publication=False):
    with closing(sqlite3.connect(filename)) as output:
        db.backup(output)
        if compact:
            with output:
                output.execute("DROP INDEX IF EXISTS work_queue")
                if publication and output.execute("""
                    SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'full_review_chunks'
                """).fetchone():
                    output.execute("""
                        UPDATE full_review_chunks SET data = NULL,
                            state = CASE WHEN state = 'leased' THEN 'pending' ELSE state END,
                            lease = NULL, lease_until = 0
                        WHERE data IS NOT NULL OR state = 'leased'
                    """)
                records = output.execute("SELECT id, metadata FROM works WHERE metadata IS NOT NULL")
                for key, raw in records:
                    data = json.loads(raw)
                    projected = project_metadata(data)
                    if data != projected:
                        output.execute("UPDATE works SET metadata = ? WHERE id = ?",
                                       (json.dumps(projected), key))
                if publication:
                    from publication import sanitize_publication
                    sanitize_publication(output)
            output.execute("VACUUM")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default="crawl/citations.sqlite")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("seed")
    add.add_argument("ids", nargs="+")
    add.add_argument("--evidence", required=True)
    crawl = commands.add_parser("run")
    crawl.add_argument("--max-depth", type=int, default=128, choices=range(129), metavar="0..128")
    crawl.add_argument("--max-fetches", type=int)
    commands.add_parser("status")
    imported = commands.add_parser("import-record")
    imported.add_argument("id")
    imported.add_argument("filename", type=argparse.FileType())
    batch = commands.add_parser("batch-url")
    batch.add_argument("--max-depth", type=int, default=128, choices=range(1, 129),
                       metavar="1..128")
    batch.add_argument("--limit", type=int, default=100, choices=range(1, 101),
                       metavar="1..100")
    batch.add_argument("--kind", choices=("openalex", "doi"), default="openalex")
    batch.add_argument("--batches", type=int, default=1, choices=range(1, 5))
    batch_import = commands.add_parser("import-batch")
    batch_import.add_argument("filename", type=argparse.FileType())
    batch_import.add_argument("--evidence", required=True)
    snapshot = commands.add_parser("snapshot")
    snapshot.add_argument("filename")
    snapshot.add_argument("--compact", action="store_true",
                          help="Keep supported bibliographic fields and evidenced citation rows.")
    checkpoint = commands.add_parser("checkpoint")
    checkpoint.add_argument("directory", type=Path)
    restored = commands.add_parser("restore")
    restored.add_argument("manifest", type=Path)
    restored.add_argument("destination", type=Path)
    graph = commands.add_parser("import-graph")
    graph.add_argument("filename", type=Path)
    graph.add_argument("--root", type=Path, default=Path("."))
    graph.add_argument("--root-locator", action="append",
                       help="Original web seed, with depth zero. Repeat for each seed.")
    unavailable = commands.add_parser("mark-unavailable")
    unavailable.add_argument("id")
    unavailable.add_argument("--http-status", type=int, choices=(404, 410), required=True)
    mark = commands.add_parser("mark")
    mark.add_argument("id")
    mark.add_argument("state", choices=("read", "summarized"))
    mark.add_argument("--evidence", required=True)
    flag = commands.add_parser("flag")
    flag.add_argument("id")
    flag.add_argument("--evidence", required=True)
    flag.add_argument("--reason", required=True)
    pause = commands.add_parser("record-rate-limit")
    pause.add_argument("--until", required=True, help="ISO 8601 time with a timezone.")
    pause.add_argument("--scope", choices=("batch", "all"), default="batch")
    pause.add_argument("--evidence", required=True)
    pause.add_argument("--reason", required=True)
    args = parser.parse_args()
    if args.command == "restore":
        from checkpoint import restore
        try:
            restore(args.manifest, args.destination)
        except (OSError, ValueError, KeyError, TypeError, sqlite3.DatabaseError) as error:
            parser.error(str(error))
        return
    with closing(connect(args.db)) as db:
        if args.command == "seed":
            seed(db, args.ids, args.evidence)
        elif args.command == "run":
            run(db, args.max_depth, args.max_fetches)
        elif args.command == "status":
            with db:
                db.execute("BEGIN")
                status(db)
        elif args.command == "import-graph":
            seeds = args.root_locator or [
                "https://eriskii.net/research/inkling-ikv",
                "https://github.com/Eriskii/erisinky",
                "https://github.com/Eriskii/inkling-ikv",
            ]
            import_graph(db, args.filename, args.root, seeds)
        elif args.command == "record-rate-limit":
            try:
                resume_at = datetime.fromisoformat(args.until.replace("Z", "+00:00"))
                if resume_at.tzinfo is None:
                    raise ValueError("Expected a timezone on --until.")
            except ValueError as error:
                parser.error(str(error))
            with db:
                record_pause(db, args.scope, resume_at.timestamp(), args.reason, args.evidence)
        elif args.command == "batch-url":
            batch_url(db, args.max_depth, args.limit, args.kind, args.batches)
        elif args.command == "import-batch":
            with args.filename:
                records = json.load(args.filename)["results"]
            try:
                import_batch(db, records, args.evidence)
            except ValueError as error:
                parser.error(str(error))
        elif args.command == "snapshot":
            if os.path.exists(args.filename):
                parser.error("Snapshot destination already exists.")
            save_snapshot(db, args.filename, args.compact)
        elif args.command == "checkpoint":
            from checkpoint import publish
            try:
                with tempfile.TemporaryDirectory() as temporary:
                    database = Path(temporary) / "checkpoint.sqlite"
                    save_snapshot(db, database, True, publication=True)
                    manifest = publish(database, args.directory)
            except (OSError, ValueError, sqlite3.DatabaseError) as error:
                parser.error(str(error))
            print(json.dumps(manifest["summary"], sort_keys=True))
        else:
            key = lookup(args.id)
            row = db.execute("SELECT * FROM works WHERE id = ?", (key,)).fetchone()
            if row is None:
                parser.error(f"Unknown work: {args.id}")
            if args.command == "import-record":
                with args.filename, db:
                    ingest(db, row, json.load(args.filename))
            elif args.command == "mark-unavailable":
                if row["state"] not in ("queued", "retry", "unavailable"):
                    parser.error("Only unresolved works can be marked unavailable.")
                with db:
                    db.execute("""
                        UPDATE works SET state = 'unavailable', error = ?, retry_at = 0,
                            attempts = attempts + 1 WHERE id = ?
                    """, (f"HTTP {args.http_status} from {API}{key}", key))
            elif args.command == "flag":
                with db:
                    db.execute("INSERT OR REPLACE INTO work_flags VALUES (?, ?, ?)",
                               (row["canonical_id"] or key, args.evidence, args.reason))
            else:
                with db:
                    db.execute("""
                        UPDATE works SET reading_state = ?, reading_evidence = ? WHERE id = ?
                    """, (args.state, args.evidence, row["canonical_id"] or key))


if __name__ == "__main__":
    main()
