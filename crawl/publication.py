"""Remove restricted referral URLs from a public copy of the citation database."""

from functools import lru_cache
from pathlib import Path
import re
import sys
from urllib.parse import parse_qsl, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from webcrawl.public_fetch import CREDENTIAL_QUERY_FIELDS, referral_restriction, strip_tracking

URL = re.compile(r"""https?://[^\s<>"'\\`]+""", re.IGNORECASE)
REDACTED = "[restricted referral redacted]"


@lru_cache(maxsize=32768)
def clean_url(value):
    try:
        parts = urlsplit(value)
        if (referral_restriction(value) or
                any(key.casefold() in CREDENTIAL_QUERY_FIELDS
                    for key, _ in parse_qsl(parts.query, keep_blank_values=True))):
            return REDACTED
        return strip_tracking(value)
    except ValueError:
        return REDACTED


def clean_text(value):
    def replace(match):
        original = match.group()
        url = original.rstrip(".,;")
        while url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1]
        return clean_url(url) + original[len(url):]

    return URL.sub(replace, value)


def quote_identifier(value):
    return '"' + value.replace('"', '""') + '"'


def sanitize_publication(db):
    # A normalized source URL can coincide with an existing one. Retain both
    # sets of citation and metadata relationships under the surviving source.
    for source_id, url in db.execute("SELECT id, url FROM sources").fetchall():
        clean = clean_text(url)
        if clean == url:
            continue
        existing = db.execute("SELECT id FROM sources WHERE url = ?", (clean,)).fetchone()
        if existing is None:
            db.execute("UPDATE sources SET url = ? WHERE id = ?", (clean, source_id))
            continue
        for table, columns in (("citations", "citing, cited"), ("work_evidence", "work_id")):
            db.execute(f"""
                INSERT OR IGNORE INTO {table} ({columns}, source_id)
                SELECT {columns}, ? FROM {table} WHERE source_id = ?
            """, (existing[0], source_id))
            db.execute(f"DELETE FROM {table} WHERE source_id = ?", (source_id,))
        db.execute("DELETE FROM sources WHERE id = ?", (source_id,))

    tables = db.execute("""
        SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'
    """).fetchall()
    for (name,) in tables:
        if name == "sources":
            continue
        table = quote_identifier(name)
        columns = [quote_identifier(info[1]) for info in db.execute(f"PRAGMA table_info({table})")
                   if info[2].upper() == "TEXT"]
        if not columns:
            continue
        predicates = " OR ".join(f"instr(lower({column}), 'http') > 0" for column in columns)
        matching = db.execute(f"SELECT rowid, {', '.join(columns)} FROM {table} WHERE {predicates}")
        changes = []
        for rowid, *values in matching:
            cleaned = [clean_text(value) if isinstance(value, str) else value for value in values]
            if cleaned != values:
                changes.append((rowid, cleaned))
        assignments = ", ".join(f"{column} = ?" for column in columns)
        for rowid, cleaned in changes:
            result = db.execute(f"UPDATE OR IGNORE {table} SET {assignments} WHERE rowid = ?",
                                (*cleaned, rowid))
            if result.rowcount == 0:
                # All text columns were updated together. A duplicate key may
                # result after sanitizing historical copies of the same edge.
                db.execute(f"DELETE FROM {table} WHERE rowid = ?", (rowid,))
