"""Persist retrieved documents and their body links in a resumable BFS queue."""

import argparse
import csv
from collections import defaultdict, deque
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sqlite3
import time
from urllib.parse import urljoin, urlsplit, urlunsplit

from public_fetch import validate_url
from update import QUEUE, canonical_url

MAX_DEPTH = 32
MAX_ATTEMPTS = 4
SNAPSHOT_TABLES = (
    ("documents", "depth, url"),
    ("links", "source, target, locator"),
    ("redirects", "document, source, target"),
    ("readings", "url"),
)
DOCUMENT_EXTENSIONS = {".html", ".htm", ".md", ".txt", ".pdf", ".rst", ".mdx", ".json"}
IGNORED_REGIONS = {"nav", "footer", "aside", "header", "script", "style", "svg", "noscript"}
CONTENT_REGIONS = {"main", "article"}
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
IGNORED_PATH = re.compile(r"^/(?:login|signup|search|settings|sponsors)(?:/|$)")
NON_REFERENCE_SECTION = re.compile(
    r"^(?:table(?: of contents)?|thanks|acknowledg(?:e)?ments?|named sponsors|priority sponsor|"
    r"sponsors?|contributors|community|ways to get involved|support|projects using .+|license)$",
    re.I,
)
NAVIGATION_ANCHOR = re.compile(r"^(?:home|back to top|back(?: \(home\))?|previous|next|edit this page)$", re.I)
IGNORED_REPO_PATH = re.compile(r"^/[^/]+/[^/]+/(?:issues|pull|pulls|actions|security|stargazers|forks)(?:/|$)")


def open_database(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.executescript("""
    CREATE TABLE IF NOT EXISTS documents (
        url TEXT PRIMARY KEY, depth INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'pending',
        attempts INTEGER NOT NULL DEFAULT 0, retry_at REAL NOT NULL DEFAULT 0,
        effective_url TEXT, content_type TEXT, title TEXT, fingerprint TEXT, error TEXT
    );
    CREATE TABLE IF NOT EXISTS links (
        source TEXT NOT NULL, target TEXT NOT NULL, fragment TEXT NOT NULL, anchor TEXT NOT NULL,
        locator TEXT NOT NULL, kind TEXT NOT NULL, PRIMARY KEY (source, target, fragment, anchor, locator)
    );
    CREATE TABLE IF NOT EXISTS redirects (
        document TEXT NOT NULL, source TEXT NOT NULL, target TEXT NOT NULL,
        http_status INTEGER NOT NULL, PRIMARY KEY (document, source, target)
    );
    CREATE TABLE IF NOT EXISTS readings (
        url TEXT PRIMARY KEY, state TEXT NOT NULL, detail TEXT NOT NULL, updated_at INTEGER NOT NULL
    );
    CREATE INDEX IF NOT EXISTS queue_order ON documents (status, depth, retry_at);
    """)
    return db


def enqueue(db, url, depth):
    db.execute("""
        INSERT INTO documents (url, depth) VALUES (?, ?)
        ON CONFLICT (url) DO UPDATE SET depth = excluded.depth
        WHERE excluded.depth < documents.depth
    """, (url, depth))
    db.execute("""
        UPDATE documents SET status='pending' WHERE url=? AND status='outside citation traversal'
    """, (url,))


class BodyParser(HTMLParser):
    def __init__(self, content_regions):
        super().__init__(convert_charrefs=True)
        self.content_regions = content_regions
        self.stack = []
        self.heading = ""
        self.links = []
        self.title_parts = []
        self.anchor = None
        self.heading_parts = None
        self.ignored_depths = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        role = attrs.get("role", "").lower()
        if role in {"navigation", "banner", "contentinfo", "complementary"}:
            ignored_depth = len(self.stack)
            self.ignored_depths.add(ignored_depth)
        if tag not in VOID_TAGS:
            self.stack.append(tag)
        if tag in CONTENT_REGIONS:
            self.heading = attrs.get("id") or self.heading
        if not any(region in self.stack for region in self.content_regions):
            return
        if self.ignored_depths or any(region in self.stack for region in IGNORED_REGIONS):
            return
        if tag in {"h1", "h2", "h3", "h4"}:
            self.heading_parts = [attrs.get("id") or "", []]
        if tag == "a" and "href" in attrs:
            self.anchor = (attrs["href"], [], self.heading)

    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            href, parts, locator = self.anchor
            self.links.append((href, " ".join(" ".join(parts).split()), locator))
            self.anchor = None
        if tag in {"h1", "h2", "h3", "h4"} and self.heading_parts:
            locator, parts = self.heading_parts
            self.heading = locator or " ".join(" ".join(parts).split())
            self.heading_parts = None
        if tag in self.stack:
            index = len(self.stack) - 1 - self.stack[::-1].index(tag)
            del self.stack[index:]
            self.ignored_depths = {depth for depth in self.ignored_depths if depth < index}

    def handle_data(self, data):
        if "title" in self.stack:
            self.title_parts.append(data)
        if self.anchor is not None:
            self.anchor[1].append(data)
        if self.heading_parts is not None:
            self.heading_parts[1].append(data)


def markdown_links(text):
    heading = ""
    fenced = False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        elif not fenced:
            if line.startswith("#"):
                heading = line.lstrip("# ")
            for link in re.finditer(r"(?<!!)\[([^]]+)\]\((https?://[^\s)]+|[^\s:)]+)\)", line):
                yield link[2], link[1], heading


def usable_target(base, raw_url, anchor):
    if not raw_url or raw_url.startswith("#") or not anchor:
        return None, "", False
    addressed = urljoin(base, raw_url)
    parts = urlsplit(addressed)
    if parts.scheme not in {"http", "https"} or not parts.hostname or parts.username:
        return None, "", False
    host = parts.hostname.lower()
    if "." not in host or host.endswith((".localhost", ".local", ".internal")):
        return None, "", False
    if host[0].isdigit() and re.fullmatch(r"[\d.]+", host):
        return None, "", False
    target = canonical_url(addressed)
    suffix = Path(parts.path).suffix
    if target and suffix and suffix.lower() not in DOCUMENT_EXTENSIONS:
        return None, "", False
    if IGNORED_PATH.match(parts.path):
        return None, "", False
    if host == "github.com" and IGNORED_REPO_PATH.match(parts.path):
        return None, "", False
    is_academic = target is None
    if is_academic:
        target = urlunsplit(("https", host, parts.path, parts.query, ""))
    try:
        validate_url(target)
    except ValueError:
        return None, "", False
    return target, parts.fragment, is_academic


def navigation_link(source, target, anchor, locator):
    section = locator.replace("_", " ")
    if NON_REFERENCE_SECTION.fullmatch(section) or NAVIGATION_ANCHOR.fullmatch(anchor.strip("← ")):
        return True
    source_host = urlsplit(source).hostname or ""
    target_parts = urlsplit(target)
    if source_host.endswith(".wikipedia.org"):
        if target_parts.hostname and target_parts.hostname.endswith(".wikipedia.org"):
            return True
        return not bool(re.search(r"references|notes|sources|further reading|bibliography|external links", section, re.I))
    if target_parts.hostname and target_parts.hostname.endswith(".wikipedia.org"):
        return bool(re.match(r"^/wiki/(?:Category|File|Special|Template|Portal|Help|Wikipedia|User|Talk):", target_parts.path))
    return False


def propagate_depth(db, url, depth):
    frontier = [(url, depth)]
    while frontier:
        source, source_depth = frontier.pop()
        if source_depth >= MAX_DEPTH:
            continue
        for row in db.execute("SELECT DISTINCT target FROM links WHERE source = ? AND kind = 'web'", (source,)):
            target = row["target"]
            known = db.execute("SELECT depth, status FROM documents WHERE url = ?", (target,)).fetchone()
            if (known is None or known["depth"] > source_depth + 1
                    or known["status"] == "outside citation traversal"):
                enqueue(db, target, source_depth + 1)
                frontier.append((target, source_depth + 1))


def ingest(db, url, body_path, metadata):
    record = db.execute("SELECT depth, attempts FROM documents WHERE url = ?", (url,)).fetchone()
    if record is None:
        raise SystemExit(f"URL is absent from queue: {url}")
    for redirect in metadata.get("redirects", []):
        db.execute("INSERT OR IGNORE INTO redirects VALUES (?, ?, ?, ?)",
                   (url, redirect["source"], redirect["target"], redirect["status"]))
    effective = metadata.get("url_effective") or url
    http_status = metadata.get("http_code", 0)
    mime = (metadata.get("content_type") or "").split(";")[0].lower()
    if metadata.get("exitcode", 0) or not body_path.is_file():
        attempts = record["attempts"] + 1
        retry = not metadata.get("blocked") and (http_status in {0, 408, 425, 429} or http_status >= 500)
        status = "retry" if retry and attempts < MAX_ATTEMPTS else "unavailable"
        error = metadata.get("errormsg") or f"HTTP {http_status}"
        db.execute("""
            UPDATE documents SET status=?, attempts=?, retry_at=?, effective_url=?, error=? WHERE url=?
        """, (status, attempts, time.time() + min(3600, 60 * 2 ** attempts), effective, error, url))
        return
    data = body_path.read_bytes()
    text = data.decode("utf-8", errors="replace").replace("\x00", "")
    if mime == "text/html":
        host = urlsplit(effective).hostname
        regions = {"article"} if host == "github.com" else CONTENT_REGIONS
        parser = BodyParser(regions)
        parser.feed(text)
        if host != "github.com" and not parser.links:
            parser = BodyParser({"body"})
            parser.feed(text)
        title = " ".join(" ".join(parser.title_parts).split())
        links = parser.links
        is_interstitial = re.fullmatch(
            r"just a moment[.…]*|access denied|attention required!?|verify you are human",
            title, re.I,
        )
        status = "extracted" if (links or title) and not is_interstitial else "content unavailable"
        if is_interstitial:
            links = []
    elif mime in {"text/plain", "text/markdown"}:
        title = next((line[2:] for line in text.splitlines() if line.startswith("# ")), "")
        links = list(markdown_links(text))
        status = "extracted"
    else:
        title, links = "", []
        status = "retrieved non-html"
    db.execute("""
      UPDATE documents SET status=?, attempts=attempts+1, effective_url=?, content_type=?, title=?,
      fingerprint=?, error=NULL WHERE url=?
    """, (status, effective, mime, title, sha256(data).hexdigest(), url))
    for href, anchor, locator in links:
        target, fragment, is_academic = usable_target(effective, href, anchor)
        if target and target != url and target != canonical_url(effective):
            kind = "academic" if is_academic else "web"
            if navigation_link(effective, target, anchor, locator):
                kind = "navigation"
            db.execute("INSERT OR IGNORE INTO links VALUES (?, ?, ?, ?, ?, ?)",
                       (url, target, fragment, anchor, locator, kind))
    propagate_depth(db, url, record["depth"])


def refresh_traversal(db):
    db.execute("BEGIN IMMEDIATE")
    adjacency = defaultdict(set)
    links = db.execute("SELECT rowid, * FROM links").fetchall()
    for row in links:
        anchor = row["anchor"].replace("\x00", "")
        locator = row["locator"].replace("\x00", "")
        if row["kind"] == "navigation" or navigation_link(row["source"], row["target"], anchor, locator):
            db.execute("UPDATE OR IGNORE links SET kind='navigation', anchor=?, locator=? WHERE rowid=?",
                       (anchor, locator, row["rowid"]))
        else:
            db.execute("UPDATE OR IGNORE links SET anchor=?, locator=? WHERE rowid=?",
                       (anchor, locator, row["rowid"]))
            if row["kind"] == "web":
                adjacency[row["source"]].add(row["target"])
    db.execute("DELETE FROM links WHERE instr(anchor, char(0)) OR instr(locator, char(0))")
    depths = {}
    with QUEUE.open(newline="") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            if row["depth"] and int(row["depth"]) <= MAX_DEPTH:
                depths[row["url"]] = int(row["depth"])
    frontier = deque(depths)
    while frontier:
        source = frontier.popleft()
        depth = depths[source] + 1
        if depth > MAX_DEPTH:
            continue
        for target in adjacency[source]:
            if depth < depths.get(target, MAX_DEPTH + 1):
                depths[target] = depth
                frontier.append(target)
    for row in db.execute("SELECT url, status FROM documents").fetchall():
        url = row["url"]
        if url in depths:
            status = "pending" if row["status"] == "outside citation traversal" else row["status"]
            db.execute("UPDATE documents SET depth=?, status=? WHERE url=?", (depths[url], status, url))
        elif row["status"] in {"pending", "retry"}:
            db.execute("UPDATE documents SET status='outside citation traversal' WHERE url=?", (url,))
    for url, depth in depths.items():
        enqueue(db, url, depth)


def write_snapshot(db, directory):
    db.execute("BEGIN")
    directory.mkdir(parents=True, exist_ok=True)
    for table, order in SNAPSHOT_TABLES:
        rows = db.execute(f"SELECT * FROM {table} ORDER BY {order}")
        with (directory / f"{table}.tsv").open("w", newline="") as output:
            writer = csv.writer(output, delimiter="\t", lineterminator="\n")
            writer.writerow([column[0] for column in rows.description])
            writer.writerows(rows)


def restore_snapshot(db, directory, refetch_unreviewed):
    db.execute("BEGIN IMMEDIATE")
    if any(db.execute(f"SELECT 1 FROM {table} LIMIT 1").fetchone() for table, _ in SNAPSHOT_TABLES):
        raise ValueError("Restore requires a new or empty database")
    for table, _ in SNAPSHOT_TABLES:
        columns = db.execute(f"PRAGMA table_info({table})").fetchall()
        with (directory / f"{table}.tsv").open(newline="") as source:
            rows = csv.reader(source, delimiter="\t")
            if next(rows, None) != [column["name"] for column in columns]:
                raise ValueError(f"Snapshot column mismatch in {table}")
            placeholders = ", ".join("?" for _ in columns)
            db.executemany(f"INSERT INTO {table} VALUES ({placeholders})", rows)
    db.execute("UPDATE readings SET state='queued', updated_at=0 WHERE state='staged'")
    if refetch_unreviewed:
        with QUEUE.open(newline="") as queue:
            already_read = [(row["url"],) for row in csv.DictReader(queue, delimiter="\t")
                            if row["status"] == "summarized"]
        db.execute("CREATE TEMP TABLE existing_summaries (url TEXT PRIMARY KEY)")
        db.executemany("INSERT OR IGNORE INTO existing_summaries VALUES (?)", already_read)
        db.execute("""
            UPDATE documents SET status='pending', attempts=0, retry_at=0
            WHERE status='extracted' AND url NOT IN (SELECT url FROM existing_summaries)
              AND url NOT IN (SELECT url FROM readings WHERE state='reviewed')
        """)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", required=True, type=Path)
    command = parser.add_subparsers(dest="command", required=True)
    command.add_parser("seed")
    command.add_parser("refresh-traversal")
    pending = command.add_parser("pending")
    pending.add_argument("--count", type=int, default=10)
    receive = command.add_parser("ingest")
    receive.add_argument("url")
    receive.add_argument("body", type=Path)
    receive.add_argument("metadata")
    dump = command.add_parser("snapshot")
    dump.add_argument("output", type=Path)
    restore = command.add_parser("restore")
    restore.add_argument("directory", type=Path)
    restore.add_argument("--refetch-unreviewed", action="store_true")
    options = parser.parse_args()
    with open_database(options.db) as db:
        if options.command == "seed":
            with QUEUE.open() as queue:
                for row in csv.DictReader(queue, delimiter="\t"):
                    if row["depth"] and int(row["depth"]) <= MAX_DEPTH:
                        enqueue(db, row["url"], int(row["depth"]))
                        propagate_depth(db, row["url"], int(row["depth"]))
        elif options.command == "refresh-traversal":
            refresh_traversal(db)
        elif options.command == "pending":
            rows = db.execute("""
                SELECT url FROM documents WHERE status IN ('pending', 'retry')
                AND depth <= ? AND retry_at <= ?
                ORDER BY depth, attempts, url LIMIT ?
            """, (MAX_DEPTH, time.time(), options.count))
            print(json.dumps([row["url"] for row in rows]))
        elif options.command == "ingest":
            ingest(db, options.url, options.body, json.loads(options.metadata))
        elif options.command == "snapshot":
            write_snapshot(db, options.output)
        else:
            restore_snapshot(db, options.directory, options.refetch_unreviewed)



if __name__ == "__main__":
    main()
