"""Persist retrieved documents and their body links in a resumable BFS queue."""

import argparse
from codecs import BOM_UTF16_BE, BOM_UTF16_LE, BOM_UTF32_BE, BOM_UTF32_LE
import csv
from collections import Counter, defaultdict, deque
from hashlib import sha256
from html import unescape
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import sqlite3
import time
import tempfile
from urllib.parse import urljoin, urlsplit, urlunsplit

from citation_table import citation_lines, manifest_path, publish_table
from docx_text import DOCX_MIME, docx_content
from pdf_text import annotation_links, pdf_pages, printed_links
from printed_refs import printed_references
from public_fetch import referral_restriction, strip_tracking, validate_url
from update import QUEUE, canonical_url, inline_destination

MAX_DEPTH = 128
MAX_ATTEMPTS = 4
DOCUMENT_PART_BYTES = 960 * 1024
STRUCTURED_DOCUMENT_MIMES = ("application/pdf", DOCX_MIME)
READABLE_MIMES = ("text/html", "text/plain", "text/markdown", *STRUCTURED_DOCUMENT_MIMES)
SNAPSHOT_TABLES = (
    ("documents", "depth, url"),
    ("links", "source, target, locator"),
    ("redirects", "document, source, target"),
    ("readings", "url"),
    ("reading_chunks", "url, fingerprint, ordinal"),
    ("blocked_referrals", "source, target_host, anchor, locator"),
    ("host_cooldowns", "host"),
)
ASSET_EXTENSIONS = {
    ".avif", ".css", ".gif", ".ico", ".jpeg", ".jpg", ".mp3", ".mp4", ".otf", ".png",
    ".svg", ".ttf", ".wav", ".webm", ".webp", ".woff", ".woff2", ".gguf", ".safetensors",
    ".bin", ".zip", ".tar", ".gz", ".tgz", ".dmg", ".pkg", ".exe", ".whl",
}
IGNORED_REGIONS = {"head", "title", "nav", "footer", "script", "style", "svg", "noscript"}
CONTENT_REGIONS = {"main", "article"}
CODE_REGIONS = {"code", "pre", "kbd", "samp"}
CACHE_ROOTS = (Path("/tmp").resolve(), Path(__file__).resolve().parents[1] / ".jj")
FETCHED_BODY_LIMIT = 2_500_000
REGISTERED_BODY_LIMIT = 10_000_000
VOID_TAGS = {"area", "base", "br", "col", "embed", "frame", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
FRAMESET_LOCATOR = "HTML frameset"
CHROME_CLASSES = {"catlinks", "navbox", "vertical-navbox", "mw-editsection", "mw-hidden-catlinks"}
IGNORED_PATH = re.compile(r"^/(?:login|signup|register|settings)(?:/|$)")
NAVIGATION_ANCHOR = re.compile(r"^(?:back to top|edit this page)$", re.I)
WIKIMEDIA_DOMAINS = ("wikipedia.org", "wikimedia.org", "wikimediafoundation.org", "wikidata.org",
                     "mediawiki.org", "wiktionary.org", "wikibooks.org", "wikinews.org",
                     "wikiquote.org", "wikisource.org", "wikiversity.org", "wikivoyage.org")
EXTRA_REQUESTS_BY_HOST = {"github.com": 3, "wikimedia.org": 0}
NON_DOCUMENT_REDIRECTS = {
    ("www.itl.nist.gov", "www.nist.gov", "/itl"): (
        ("/iad/894.02/related_projects/muc/",), "Historical NIST MUC document redirects to the current ITL homepage"),
    ("www.h-online.com", "www.heise.de", "/en"): (
        ("/",), "Historical H Online page redirects to the current Heise homepage"),
    ("www.lexico.com", "www.dictionary.com", ""): (
        ("/definition/", "/en/definition/"), "Historical Lexico definition redirects to the Dictionary.com homepage"),
    ("www.indiana.edu", "bloomington.iu.edu", ""): (
        ("/~",), "Historical Indiana University page redirects to the university homepage"),
    ("www.zdnet.co.uk", "www.zdnet.com", ""): (
        ("/news/",), "Historical ZDNET article redirects to the publisher homepage"),
    ("www.zdnetasia.com", "www.zdnet.com", ""): (
        ("/news/",), "Historical ZDNET article redirects to the publisher homepage"),
    ("www.newscientist.com", "www.newscientist.com", ""): (
        ("/channel/",), "Historical New Scientist article redirects to the publisher homepage"),
    ("www.newscientistspace.com", "www.newscientist.com", ""): (
        ("/article/",), "Historical New Scientist article redirects to the publisher homepage"),
    ("geocities.com", "www.yahoo.com", ""): (
        ("/",), "Historical GeoCities page redirects to the current Yahoo homepage"),
    ("www.geocities.com", "www.yahoo.com", ""): (
        ("/",), "Historical GeoCities page redirects to the current Yahoo homepage"),
    ("www.panafril10n.org", "www.elarenalhotel.com", "/panafril10norg"): (
        ("/index.php/PanAfrLoc/", "/wikidoc/pmwiki.php/PanAfrLoc/"),
        "Historical PanAfriL10n entry redirects to the general project landing"),
    ("catalog.princeton.edu", "catalog.princeton.edu", "/challenge"): (
        ("/cgi-bin/Pwebrecon.cgi",), "Library lookup redirects to a publisher access interstitial"),
    ("opac.apiit.edu.my", "opac.apu.edu.my", ""): (
        ("/cgi-bin/koha/opac-search.pl",), "Library lookup redirects to a login page"),
}


def open_database(path):
    db = sqlite3.connect(path, timeout=60)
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
    CREATE TABLE IF NOT EXISTS reading_chunks (
        url TEXT NOT NULL, fingerprint TEXT NOT NULL, ordinal INTEGER NOT NULL,
        total INTEGER NOT NULL, state TEXT NOT NULL, updated_at INTEGER NOT NULL,
        findings TEXT NOT NULL DEFAULT '', attempts INTEGER NOT NULL DEFAULT 0,
        PRIMARY KEY (url, fingerprint, ordinal)
    );
    CREATE TABLE IF NOT EXISTS blocked_referrals (
        source TEXT NOT NULL, target_host TEXT NOT NULL, anchor TEXT NOT NULL, locator TEXT NOT NULL,
        reason TEXT NOT NULL, PRIMARY KEY (source, target_host, anchor, locator, reason)
    );
    CREATE TABLE IF NOT EXISTS local_bodies (
        fingerprint TEXT PRIMARY KEY, path TEXT UNIQUE NOT NULL
    );
    CREATE TABLE IF NOT EXISTS host_cooldowns (
        host TEXT PRIMARY KEY, retry_at REAL NOT NULL
    );
    CREATE INDEX IF NOT EXISTS queue_order ON documents (status, depth, retry_at);
    """)
    return db


def crawl_host(host):
    if host and any(host == domain or host.endswith("." + domain) for domain in WIKIMEDIA_DOMAINS):
        return "wikimedia.org"
    return host


def html_content_regions(url):
    location = urlsplit(url)
    parts = location.path.strip("/").split("/")
    if location.hostname == "github.com" and len(parts) >= 2:
        if len(parts) > 2 and parts[2] == "wiki":
            return {"article", "#wiki-body"}
        if len(parts) == 4 and parts[2] in {"issues", "discussions", "pull"} and parts[3].isdigit():
            return {"article", ".markdown-body"}
        return {"article"}
    return CONTENT_REGIONS


def pending_urls(db, count, focus, spread_hosts):
    now = time.time()
    cooling = {row["host"] for row in db.execute(
        "SELECT host FROM host_cooldowns WHERE retry_at>?", (now,)
    )}
    chosen = []
    spares = []
    hosts = set()
    extras_per_host = Counter()
    shallowest = None
    for url, depth in db.execute("""
        SELECT url, depth FROM documents WHERE status IN ('pending', 'retry')
        AND depth <= ? AND retry_at <= ? ORDER BY depth, attempts, url
    """, (MAX_DEPTH, now)):
        if len(chosen) >= count or (spread_hosts and shallowest is not None and depth != shallowest):
            break
        if focus and url not in focus:
            continue
        host = crawl_host(urlsplit(url).hostname)
        if host in cooling:
            continue
        if spread_hosts and host in hosts:
            if extras_per_host[host] < EXTRA_REQUESTS_BY_HOST.get(host, 1):
                spares.append(url)
                extras_per_host[host] += 1
            continue
        chosen.append(url)
        shallowest = depth
        hosts.add(host)
    return (chosen + spares)[:count]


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
    def __init__(self, content_regions, *, include_printed=False):
        super().__init__(convert_charrefs=True)
        self.content_regions = content_regions
        self.content_classes = {region[1:] for region in content_regions if region.startswith(".")}
        self.content_ids = {region[1:] for region in content_regions if region.startswith("#")}
        self.content_depths = set()
        self.include_printed = include_printed
        self.stack = []
        self.positions = defaultdict(list)
        self.heading = ""
        self.links = []
        self.title_parts = []
        self.anchor = None
        self.heading_parts = None
        self.ignored_depths = set()

    @property
    def in_content(self):
        return not self.content_regions or bool(self.content_depths) or any(
            self.positions.get(region) for region in self.content_regions
        )

    @property
    def in_ignored_region(self):
        return bool(self.ignored_depths) or any(self.positions.get(region) for region in IGNORED_REGIONS)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "frame" and self.positions.get("frameset") and attrs.get("src"):
            self.links.append((attrs["src"], attrs.get("title") or attrs.get("name") or "", FRAMESET_LOCATOR))
        if tag in VOID_TAGS:
            return
        role = (attrs.get("role") or "").lower()
        classes = set((attrs.get("class") or "").split())
        element_id = attrs.get("id")
        if role in {"navigation", "banner", "contentinfo", "search"} or classes & CHROME_CLASSES:
            self.ignored_depths.add(len(self.stack))
        if classes & self.content_classes or element_id in self.content_ids:
            if not self.content_depths:
                self.heading = element_id or ""
            self.content_depths.add(len(self.stack))
        self.positions[tag].append(len(self.stack))
        self.stack.append(tag)
        if tag in CONTENT_REGIONS:
            self.heading = element_id or self.heading
        if not self.in_content or self.in_ignored_region:
            return
        if tag in {"h1", "h2", "h3", "h4"}:
            self.heading_parts = [attrs.get("id") or "", []]
        if tag == "a" and attrs.get("href"):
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
        if positions := self.positions.get(tag):
            index = positions[-1]
            for item in reversed(self.stack[index:]):
                self.positions[item].pop()
            del self.stack[index:]
            self.ignored_depths = {depth for depth in self.ignored_depths if depth < index}
            self.content_depths = {depth for depth in self.content_depths if depth < index}

    def handle_data(self, data):
        if self.positions.get("title") and not self.positions.get("svg"):
            self.title_parts.append(data)
        if self.anchor is not None:
            self.anchor[1].append(data)
        if self.heading_parts is not None:
            self.heading_parts[1].append(data)
        if (self.include_printed and self.anchor is None and self.in_content
                and not self.in_ignored_region
                and not any(self.positions.get(tag) for tag in CODE_REGIONS)):
            self.links.extend(printed_references(data, self.heading))


def markdown_links(text):
    heading = ""
    fence = None
    definitions = {}
    references = []
    for line in text.splitlines():
        stripped = line.lstrip()
        marker = re.match(r"^(`{3,}|~{3,})", stripped)
        if marker:
            delimiter = marker[1][0]
            if fence is None:
                fence = delimiter
            elif fence == delimiter:
                fence = None
            continue
        if fence:
            continue
        if line.startswith("#"):
            heading = line.lstrip("# ")
        definition = re.match(r"^\s*\[([^]]+)\]:\s*<?([^\s>]+)>?", line)
        if definition:
            definitions[definition[1].casefold()] = definition[2]
            continue
        linked = set()
        for link in re.finditer(r"(?<!!)\[([^]]+)\]\(", line):
            if destination := inline_destination(line, link.end()):
                yield destination, link[1], heading
                linked.add(destination)
        for link in re.finditer(r"(?<!!)\[([^]]+)\]\[([^]]*)\]", line):
            references.append(((link[2] or link[1]).casefold(), link[1], heading))
        for link in re.finditer(r"<(https?://[^\s>]+)>", line):
            yield link[1], link[1], heading
            linked.add(link[1])
        visible = re.sub(r"(`+)(.*?)\1", "", line)
        for reference in printed_references(visible, heading):
            if reference[0] not in linked:
                yield reference
    for key, anchor, locator in references:
        if key in definitions:
            yield definitions[key], anchor, locator


def usable_target(base, raw_url, anchor):
    raw_url = (raw_url or "").strip(" \t\r\n")
    if not raw_url or raw_url.startswith("#") or not anchor:
        return None, "", False
    try:
        addressed = urljoin(base, raw_url)
        parts = urlsplit(addressed)
    except ValueError:
        return None, "", False
    if parts.scheme not in {"http", "https"} or not parts.hostname or parts.username:
        return None, "", False
    host = parts.hostname.lower()
    if "." not in host or host.endswith((".localhost", ".local", ".internal")):
        return None, "", False
    if host[0].isdigit() and re.fullmatch(r"[\d.]+", host):
        return None, "", False
    if " " in parts.path:
        parts = parts._replace(path=parts.path.replace(" ", "%20"))
        addressed = parts.geturl()
    target = canonical_url(addressed)
    suffix = Path(parts.path).suffix
    if suffix.lower() in ASSET_EXTENSIONS:
        return None, "", False
    if IGNORED_PATH.match(parts.path):
        return None, "", False
    is_academic = target is None
    if is_academic:
        target = urlunsplit((parts.scheme, host, parts.path, parts.query, ""))
    try:
        validate_url(target)
    except ValueError:
        return None, "", False
    return target, parts.fragment, is_academic


def navigation_link(target, anchor, locator):
    location = urlsplit(target)
    if location.hostname == "community.openclaw.ai":
        if (
            locator in {"related-topics-title", "suggested-topics-title"}
            or location.path in {"", "/", "/categories", "/latest", "/top"}
            or location.path.startswith(("/c/", "/tags/"))
        ):
            return True
    if location.hostname in {"cohere.com", "www.cohere.com"}:
        if (
            location.path in {"/blog", "/blog/"}
            or location.path.startswith(("/blog/tag/", "/blog/authors/"))
            or locator.casefold() == "read this next"
        ):
            return True
    if location.hostname == "urresearch.rochester.edu" and location.path in {
        "/about.action", "/contactUs.action", "/help.action", "/home.action",
        "/privacyPolicy.action", "/user/workspace.action", "/viewUserRegistration.action",
    }:
        return True
    return (
        locator.replace("_", " ").casefold() == "table of contents"
        or (locator == FRAMESET_LOCATOR and anchor.strip().casefold() in {"contents", "menu", "navigation", "toc"})
        or bool(NAVIGATION_ANCHOR.fullmatch(anchor.strip("← ")))
        or bool(IGNORED_PATH.match(location.path))
    )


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


def record_redirects(db, url, redirects):
    for redirect in redirects:
        db.execute("INSERT OR IGNORE INTO redirects VALUES (?, ?, ?, ?)",
                   (url, redirect["source"], redirect["target"], redirect["status"]))


def decode_publisher_text(data):
    if data.startswith((BOM_UTF32_BE, BOM_UTF32_LE)):
        return data.decode("utf-32", errors="replace")
    if data.startswith((BOM_UTF16_BE, BOM_UTF16_LE)):
        return data.decode("utf-16", errors="replace")
    return data.decode("utf-8-sig", errors="replace")


def unavailable_html_reason(title, text):
    title = title.casefold()
    body = text.casefold()
    if (
        title == "library of congress catalog"
        and len(body) < 2048
        and '<div id="root"></div>' in body
        and "<noscript>you need to enable javascript to run this app.</noscript>" in body
    ):
        return "Publisher catalogue returned only a JavaScript application shell"
    if (
        re.fullmatch(r"just a moment[.…]*|access denied|attention required!?|verify you are human", title)
        or (re.fullmatch(r"making sure you['’]re not a bot!?", title) and "anubis" in body)
        or (
            re.fullmatch(r"checking your browser[.…]*|verification required", title)
            and (
                "challenges.cloudflare.com" in body
                or "please wait while we verify your browser." in body
            )
        )
        or (title == "security verification" and "captcha-pad" in body and "human check" in body)
        or (
            title == "verification required — brudirect"
            and all(phrase in body for phrase in (
                "human verification", "i am not a robot", "keep automated traffic away from the site",
            ))
        )
        or (
            title == "request rejected"
            and (
                "the requested url was rejected" in body
                or "your issue id is" in body and "help desk" in body
            )
        )
    ):
        return "Publisher access interstitial"
    missing_title = re.fullmatch(r"(?:404 )?page not found(?:\s+[-–—]\s+.+)?", title)
    if missing_title or title.startswith("404"):
        message_text = unescape(text).casefold().replace("’", "'")
        if missing_title and any(message in message_text for message in (
            "the page you requested was not found",
            "the page you are looking for does not exist",
            "that page can't be found",
            "that page is no longer available",
        )):
            return "Publisher page not found"
        if any(title.startswith(prefix) and message in message_text for prefix, message in (
            ("404 error - aopa", "the page you are looking for doesn't appear to exist"),
            ("404 kukkuneq - naalakkersuisut.gl", "qupperneq nassaassaanngilaq"),
            ("404 - comune di la maddalena", "la pagina che stai cercando non è disponibile"),
            ("404 de pagina is niet gevonden", "is niet gevonden op de webserver"),
        )):
            return "Publisher page not found"
    return None


def unavailable_redirect_reason(original, destination):
    target_path = destination.path.rstrip("/")
    if not original.path.strip("/") or (destination.query and target_path != "/challenge"):
        return None
    rule = NON_DOCUMENT_REDIRECTS.get((original.hostname, destination.hostname, target_path))
    if rule and original.path.startswith(rule[0]):
        return rule[1]
    return None


def publisher_response_reason(destination, title, text):
    host = destination.hostname
    title = title.casefold()
    if host == "copilot.com" and title == "microsoft copilot | sign in":
        if "sign in to start chatting with copilot" in text.casefold():
            return "Publisher response requires sign-in"
    if host == "www.imo-official.org" and title == "page not found":
        if "international mathematical olympiad" in text.casefold():
            return "Publisher page not found"
    if host == "www.mea.gov.in" and title == (
        "404 | page not found | ministry of external affairs, government of india"
    ):
        visible = " ".join(re.sub(r"<[^>]+>", " ", unescape(text)).casefold().split())
        if "the page you're looking for is unavailable" in visible:
            return "Publisher page not found"
    return None


def ingest(db, url, body_path, metadata, *, cached=False):
    record = db.execute("SELECT depth, attempts FROM documents WHERE url = ?", (url,)).fetchone()
    if record is None:
        raise SystemExit(f"URL is absent from queue: {url}")
    redirects = metadata.get("redirects", [])
    effective = metadata.get("url_effective") or url
    http_status = metadata.get("http_code", 0)
    mime = (metadata.get("content_type") or "").split(";")[0].lower()
    if blocked_host := metadata.get("blocked_redirect_host"):
        record_blocked_referral(db, url, f"https://{blocked_host}/", "", "",
                                metadata.get("errormsg") or "Blocked redirect")
    now = time.time()
    backoff = min(3600, 60 * 2 ** (record["attempts"] + 1))
    host = crawl_host(urlsplit(effective).hostname)
    retry_after = metadata.get("retry_after") or 0
    if host and (http_status == 429 or http_status == 503 and retry_after):
        db.execute("""
            INSERT INTO host_cooldowns VALUES (?, ?)
            ON CONFLICT(host) DO UPDATE SET retry_at=max(retry_at, excluded.retry_at)
        """, (host, now + max(backoff, retry_after)))
    if metadata.get("exitcode", 0) or not body_path.is_file():
        record_redirects(db, url, redirects)
        deferred_until = metadata.get("deferred_until") or 0
        attempts = record["attempts"] + (0 if deferred_until else 1)
        retry = not metadata.get("blocked") and (http_status in {0, 408, 425, 429} or http_status >= 500)
        status = "retry" if retry and attempts < MAX_ATTEMPTS else "unavailable"
        error = metadata.get("errormsg") or f"HTTP {http_status}"
        db.execute("""
            UPDATE documents SET status=?, attempts=?, retry_at=?, effective_url=?, error=? WHERE url=?
        """, (status, attempts, max(deferred_until, now + max(backoff, retry_after)), effective, error, url))
        return
    data = body_path.read_bytes()
    digest = sha256(data).hexdigest()
    if data.startswith(b"%PDF-"):
        mime = "application/pdf"
    error = None
    if mime in {"text/html", "text/plain", "text/markdown"}:
        text = decode_publisher_text(data).replace("\x00", "")
    redirect_reason = None
    if mime == "text/html":
        original, destination = urlsplit(url), urlsplit(effective)
        host = destination.hostname
        parser = BodyParser(html_content_regions(effective), include_printed=True)
        parser.feed(text)
        if host != "github.com" and not parser.links:
            parser = BodyParser({"body"} if "body" in parser.positions else set(), include_printed=True)
            parser.feed(text)
        title = " ".join(" ".join(parser.title_parts).split())
        links = parser.links
        redirect_reason = (
            unavailable_redirect_reason(original, destination)
            or publisher_response_reason(destination, title, text)
        )
        forwarding_page = (
            host == "opennlp.sourceforge.net" and destination.path == "/"
            and title.casefold() == "redirect" and 'http-equiv="refresh"' in text.casefold()
            and "this page has moved" in text.casefold()
        )
        if redirect_reason:
            error = redirect_reason
            db.execute("UPDATE links SET kind='navigation' WHERE source=?", (url,))
        elif forwarding_page:
            error = "Publisher forwarding page contains no toolkit documentation"
        else:
            error = unavailable_html_reason(title, text)
        status = "extracted" if (links or title) and not error else "content unavailable"
        if error and not (redirect_reason or forwarding_page):
            links = []
        if status == "content unavailable" and not error:
            error = "Publisher response was empty" if not data else "Publisher response had no indexable page content"
    elif mime in {"text/plain", "text/markdown"}:
        title = next((line[2:] for line in text.splitlines() if line.startswith("# ")), "")
        links = list(markdown_links(text))
        status = "extracted"
    elif mime == "application/pdf":
        pages, links = [], []
        errors = []
        try:
            pages = pdf_pages(body_path)
        except ValueError as exc:
            errors.append(str(exc))
        title = next((line.strip()[:180] for page in pages for line in page.splitlines() if line.strip()), "")
        if not title and not errors:
            errors.append("PDF contains no extractable visible text")
        try:
            links.extend(annotation_links(body_path))
        except (KeyError, TypeError, ValueError):
            errors.append("PDF link annotations could not be read")
        links.extend(printed_links(pages))
        status = "extracted" if title else "content unavailable"
        error = ". ".join(errors) or None
    elif mime == DOCX_MIME:
        try:
            passages, links = docx_content(body_path)
            title = next(iter(passages), "")[:180]
            status = "extracted" if title else "content unavailable"
            if not title:
                error = "Word document contains no extractable visible text"
        except ValueError as exc:
            title, links = "", []
            status, error = "content unavailable", str(exc)
    else:
        title, links = "", []
        status = "retrieved non-html"
    record_redirects(db, url, redirects)
    db.execute("INSERT OR IGNORE INTO local_bodies VALUES (?, ?)", (digest, str(body_path)))
    if not cached or mime in STRUCTURED_DOCUMENT_MIMES or status == "content unavailable":
        db.execute("""
          UPDATE documents SET status=?, attempts=attempts+?, effective_url=?, content_type=?, title=?,
          fingerprint=?, error=? WHERE url=?
        """, (status, int(not cached), effective, mime, title, digest, error, url))
    for href, anchor, locator in links:
        try:
            addressed = urljoin(effective, href)
        except ValueError:
            continue
        if reason := referral_restriction(addressed):
            record_blocked_referral(db, url, addressed, anchor, locator, reason)
            continue
        target, fragment, is_academic = usable_target(effective, href, anchor)
        if target and target != url and target != canonical_url(effective):
            kind = "academic" if is_academic else "web"
            if redirect_reason or navigation_link(target, anchor, locator):
                kind = "navigation"
            db.execute("INSERT OR IGNORE INTO links VALUES (?, ?, ?, ?, ?, ?)",
                       (url, target, fragment, anchor, locator, kind))
    if not cached:
        propagate_depth(db, url, record["depth"])


def record_blocked_referral(db, source, target, anchor, locator, reason):
    if referral_restriction(source):
        return
    source = strip_tracking(source)
    try:
        host = urlsplit(target).hostname or ""
    except ValueError:
        host = ""
    host = ".".join(label for label in host.split(".") if len(label) <= 32 and not re.fullmatch(r"[a-f0-9]{16,}", label))
    def safe_label(value):
        if re.search(r"https?://", value):
            return ""
        return re.sub(r"\b[A-Za-z0-9_-]{36,}\b", "[redacted]", " ".join(value.split()))[:180]
    anchor, locator = safe_label(anchor), safe_label(locator)
    db.execute("INSERT OR IGNORE INTO blocked_referrals VALUES (?, ?, ?, ?, ?)",
               (source, host, anchor, locator, reason))


def scrub_referrals(db):
    db.execute("BEGIN IMMEDIATE")
    affected = {}
    for row in db.execute("SELECT url, effective_url FROM documents").fetchall():
        original, effective = row["url"], row["effective_url"] or ""
        if referral_restriction(original):
            affected[original] = "blocked root"
        elif reason := referral_restriction(effective):
            affected[original] = "blocked redirect"
            record_blocked_referral(db, original, effective, "", "", reason)
        elif strip_tracking(original) != original:
            clean = strip_tracking(original)
            enqueue(db, clean, db.execute("SELECT depth FROM documents WHERE url=?", (original,)).fetchone()[0])
            affected[original] = "tracking alias"
        elif effective and strip_tracking(effective) != effective:
            db.execute("UPDATE documents SET effective_url=? WHERE url=?", (strip_tracking(effective), original))
    for row in db.execute("SELECT rowid, * FROM links").fetchall():
        if row["source"] in affected or referral_restriction(row["source"]):
            db.execute("DELETE FROM links WHERE rowid=?", (row["rowid"],))
        elif reason := referral_restriction(row["target"] + ("#" + row["fragment"] if row["fragment"] else "")):
            record_blocked_referral(db, row["source"], row["target"], row["anchor"], row["locator"], reason)
            db.execute("DELETE FROM links WHERE rowid=?", (row["rowid"],))
        elif strip_tracking(row["target"]) != row["target"]:
            db.execute("UPDATE OR IGNORE links SET target=? WHERE rowid=?", (strip_tracking(row["target"]), row["rowid"]))
            db.execute("DELETE FROM links WHERE rowid=? AND target=?", (row["rowid"], row["target"]))
    for row in db.execute("SELECT rowid, * FROM redirects").fetchall():
        if referral_restriction(row["source"]) or referral_restriction(row["target"]) or row["document"] in affected:
            if reason := referral_restriction(row["target"]):
                record_blocked_referral(db, row["document"], row["target"], "", "", reason)
            db.execute("DELETE FROM redirects WHERE rowid=?", (row["rowid"],))
        else:
            updated = tuple(strip_tracking(row[key]) for key in ("source", "target"))
            if updated != (row["source"], row["target"]):
                db.execute("DELETE FROM redirects WHERE rowid=?", (row["rowid"],))
                if updated[0] != updated[1]:
                    db.execute("INSERT OR IGNORE INTO redirects VALUES (?, ?, ?, ?)",
                               (row["document"], *updated, row["http_status"]))
    for row in db.execute("SELECT rowid, source FROM blocked_referrals").fetchall():
        source = row["source"]
        if referral_restriction(source):
            db.execute("DELETE FROM blocked_referrals WHERE rowid=?", (row["rowid"],))
        elif (redacted := strip_tracking(source)) != source:
            db.execute("UPDATE OR IGNORE blocked_referrals SET source=? WHERE rowid=?",
                       (redacted, row["rowid"]))
            db.execute("DELETE FROM blocked_referrals WHERE rowid=? AND source=?",
                       (row["rowid"], source))
    for url, action in affected.items():
        db.execute("DELETE FROM readings WHERE url=?", (url,))
        db.execute("DELETE FROM reading_chunks WHERE url=?", (url,))
        if action in {"blocked root", "tracking alias"}:
            db.execute("DELETE FROM documents WHERE url=?", (url,))
        else:
            db.execute("""
                UPDATE documents SET status='account or action redirect', effective_url='', content_type='',
                    title='', fingerprint='', error='Redirect to a non-document endpoint' WHERE url=?
            """, (url,))
    print(f"Screened and cleaned {len(affected)} source records")


def local_source(path, *, limit=FETCHED_BODY_LIMIT):
    return (
        path.name.isdigit() and path.is_file() and not path.is_symlink() and not path.parent.is_symlink()
        and path.parent.name.startswith("inkling-citations.")
        and path.parent.resolve().parent in CACHE_ROOTS
        and path.stat().st_uid == os.getuid() and path.parent.stat().st_uid == os.getuid()
        and path.stat().st_size <= limit
    )


def scan_sources(db, required):
    indexed = {Path(row["path"]): row["fingerprint"] for row in db.execute("SELECT * FROM local_bodies")}
    matches = {}
    for path, fingerprint in indexed.items():
        if fingerprint in required and local_source(path, limit=REGISTERED_BODY_LIMIT):
            matches[fingerprint] = path
    if required <= matches.keys():
        return matches
    candidates = (path for root in CACHE_ROOTS for path in root.glob("inkling-citations.*/*"))
    for path in candidates:
        if path in indexed or not local_source(path):
            continue
        fingerprint = sha256(path.read_bytes()).hexdigest()
        db.execute("INSERT OR IGNORE INTO local_bodies VALUES (?, ?)", (fingerprint, str(path)))
        if fingerprint in required:
            matches[fingerprint] = path
        if required <= matches.keys():
            break
    return matches



def reextract_cached(db, mimes, focus=()):
    placeholders = ", ".join("?" for _ in mimes)
    rows = db.execute(f"""
        SELECT * FROM documents WHERE content_type IN ({placeholders})
        AND (status='extracted'
            OR (content_type IN (?, ?) AND status IN ('retrieved non-html', 'content unavailable')))
    """, (*mimes, *STRUCTURED_DOCUMENT_MIMES))
    rows = [row for row in rows if not focus or row["url"] in focus]
    source_paths = scan_sources(db, {row["fingerprint"] for row in rows})
    reprocessed = 0
    for row in rows:
        path = source_paths.get(row["fingerprint"])
        if path is None or sha256(path.read_bytes()).hexdigest() != row["fingerprint"]:
            continue
        ingest(db, row["url"], path,
               {"url_effective": row["effective_url"], "content_type": row["content_type"]},
               cached=True)
        reprocessed += 1
    print(f"Re-extracted {reprocessed} of {len(rows)} cached sources")


def refresh_traversal(db):
    db.execute("BEGIN IMMEDIATE")
    adjacency = defaultdict(set)
    unavailable_pages = {row["url"] for row in db.execute("""
        SELECT url FROM documents WHERE status='content unavailable'
    """)}
    links = db.execute("SELECT rowid, * FROM links").fetchall()
    for row in links:
        anchor = row["anchor"].replace("\x00", "")
        locator = row["locator"].replace("\x00", "")
        kind = "academic" if canonical_url(row["target"]) is None else "web"
        if navigation_link(row["target"], anchor, locator) or (
            row["source"] in unavailable_pages and row["kind"] == "navigation"
        ):
            kind = "navigation"
        if (kind, anchor, locator) != (row["kind"], row["anchor"], row["locator"]):
            db.execute("UPDATE OR IGNORE links SET kind=?, anchor=?, locator=? WHERE rowid=?",
                       (kind, anchor, locator, row["rowid"]))
        if kind == "web":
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
    for row in db.execute("SELECT url, depth, status FROM documents").fetchall():
        url = row["url"]
        depth = depths.pop(url, None)
        if depth is not None:
            status = "pending" if row["status"] == "outside citation traversal" else row["status"]
            if (depth, status) != (row["depth"], row["status"]):
                db.execute("UPDATE documents SET depth=?, status=? WHERE url=?", (depth, status, url))
        elif row["status"] in {"pending", "retry"}:
            db.execute("UPDATE documents SET status='outside citation traversal' WHERE url=?", (url,))
    db.executemany("INSERT INTO documents (url, depth) VALUES (?, ?)", depths.items())


def write_snapshot(db, directory):
    db.execute("BEGIN")
    directory.mkdir(parents=True, exist_ok=True)
    repository = Path(__file__).resolve().parents[1]
    jj = repository / ".jj"
    scratch = directory.parent
    if (
        directory.resolve().is_relative_to(repository)
        and jj.is_dir()
        and jj.stat().st_dev == directory.stat().st_dev
    ):
        scratch = jj
    with tempfile.TemporaryDirectory(prefix=".webcrawl-snapshot-", dir=scratch) as staging:
        staged = Path(staging)
        for table, order in SNAPSHOT_TABLES:
            rows = db.execute(f"SELECT * FROM {table} ORDER BY {order}")
            with (staged / f"{table}.tsv").open("w", newline="") as output:
                writer = csv.writer(output, delimiter="\t", lineterminator="\n")
                writer.writerow([column[0] for column in rows.description])
                for row in rows:
                    urls = [row[key] for key in ("url", "source", "target", "effective_url", "document")
                            if key in row.keys() and row[key]]
                    if table == "links" and row["fragment"]:
                        urls.append(row["target"] + "#" + row["fragment"])
                    if any(referral_restriction(url) or strip_tracking(url) != url for url in urls):
                        raise ValueError(f"Unsafe referral in {table}. Run scrub-referrals before publishing.")
                    writer.writerow(row)
        for snapshot in staged.iterdir():
            destination = directory / snapshot.name
            if snapshot.name == "documents.tsv":
                publish_table(snapshot, destination, part_bytes=DOCUMENT_PART_BYTES)
            elif snapshot.name == "links.tsv":
                publish_table(snapshot, destination)
            else:
                snapshot.replace(destination)


def restore_snapshot(db, directory, refetch_unreviewed):
    db.execute("BEGIN IMMEDIATE")
    if any(db.execute(f"SELECT 1 FROM {table} LIMIT 1").fetchone() for table, _ in SNAPSHOT_TABLES):
        raise ValueError("Restore requires a new or empty database")
    for table, _ in SNAPSHOT_TABLES:
        columns = db.execute(f"PRAGMA table_info({table})").fetchall()
        path = directory / f"{table}.tsv"
        if (table in {"reading_chunks", "blocked_referrals", "host_cooldowns"}
                and not (path.is_file() or manifest_path(path).is_file())):
            continue
        rows = csv.reader(citation_lines(path), delimiter="\t")
        if next(rows, None) != [column["name"] for column in columns]:
            raise ValueError(f"Snapshot column mismatch in {table}")
        placeholders = ", ".join("?" for _ in columns)
        db.executemany(f"INSERT INTO {table} VALUES ({placeholders})", rows)
    db.execute("UPDATE readings SET state='queued', updated_at=0 WHERE state='staged'")
    db.execute("UPDATE reading_chunks SET state='queued', updated_at=0 WHERE state='staged'")
    if refetch_unreviewed:
        with QUEUE.open(newline="") as queue:
            already_read = []
            for row in csv.DictReader(queue, delimiter="\t"):
                if row["status"] != "summarized":
                    continue
                note = Path(row["summary"])
                if note.is_file() and "reading_scope: Selected publisher passages" in note.read_text():
                    continue
                already_read.append((row["url"],))
        db.execute("CREATE TEMP TABLE existing_summaries (url TEXT PRIMARY KEY)")
        db.executemany("INSERT OR IGNORE INTO existing_summaries VALUES (?)", already_read)
        db.execute("""
            UPDATE documents SET status='pending', attempts=0, retry_at=0
            WHERE status='extracted' AND url NOT IN (SELECT url FROM existing_summaries)
              AND NOT EXISTS (
                  SELECT 1 FROM reading_chunks WHERE url=documents.url AND fingerprint=documents.fingerprint
                  GROUP BY url, fingerprint HAVING sum(state='reviewed')=max(total)
              )
        """)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", required=True, type=Path)
    command = parser.add_subparsers(dest="command", required=True)
    command.add_parser("seed")
    command.add_parser("refresh-traversal")
    reextract = command.add_parser("reextract-cached")
    reextract.add_argument("--mime", action="append", choices=READABLE_MIMES)
    reextract.add_argument("--focus", action="append", default=[], help="Limit re-extraction to these queued URLs")
    command.add_parser("scrub-referrals")
    pending = command.add_parser("pending")
    pending.add_argument("--count", type=int, default=10)
    pending.add_argument("--focus", action="append", default=[])
    pending.add_argument("--spread-hosts", action="store_true")
    cooldown = command.add_parser("host-cooldown")
    cooldown.add_argument("host")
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
        elif options.command == "scrub-referrals":
            scrub_referrals(db)
        elif options.command == "reextract-cached":
            reextract_cached(db, options.mime or READABLE_MIMES, set(options.focus))
        elif options.command == "refresh-traversal":
            refresh_traversal(db)
        elif options.command == "pending":
            print(json.dumps(pending_urls(db, options.count, set(options.focus), options.spread_hosts)))
        elif options.command == "host-cooldown":
            delay = db.execute("SELECT retry_at FROM host_cooldowns WHERE host=? AND retry_at>?",
                               (crawl_host(options.host), time.time())).fetchone()
            print(delay["retry_at"] if delay else 0)
        elif options.command == "ingest":
            ingest(db, options.url, options.body, json.loads(options.metadata))
        elif options.command == "snapshot":
            write_snapshot(db, options.output)
        else:
            restore_snapshot(db, options.directory, options.refetch_unreviewed)



if __name__ == "__main__":
    main()
