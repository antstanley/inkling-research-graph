"""Refresh the nonacademic citation queue while preserving reviewed sources."""

import csv
from collections import defaultdict, deque
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from citation_table import citation_exclusions, citation_key, citation_rows, manifest_path
from public_fetch import referral_restriction

ROOT = Path(__file__).resolve().parents[1]
QUEUE = ROOT / "webcrawl/queue.tsv"
REFERENCES = ROOT / "webcrawl/references.tsv"
EDGES = ROOT / "webcrawl/edges.tsv"
FIELDS = ("url", "depth", "status", "summary", "cited_by")
SEEDS = ("https://github.com/Eriskii/erisinky", "https://eriskii.net/research/inkling-ikv")
LINK = re.compile(r"\]\((?=<?https?://)")
URL_LINE = re.compile(r"^resource: ['\"]?(https?://[^\s'\"]+)", re.M)
READING_SCOPE = re.compile(r"^reading_scope: (.+)$", re.M)
FULL_REVIEW_SCOPES = {"Extracted publisher prose", "Full extracted publisher body"}
ACADEMIC_HOSTS = {
    "arxiv.org", "aclanthology.org", "openreview.net", "doi.org", "dx.doi.org", "dl.acm.org",
    "proceedings.neurips.cc", "papers.neurips.cc", "proceedings.mlsys.org",
    "proceedings.mlr.press", "ieeexplore.ieee.org", "usenix.org", "www.usenix.org",
    "pmlr.org", "semanticscholar.org", "api.semanticscholar.org",
}


def canonical_url(url):
    url = url.rstrip(".,;")
    if referral_restriction(url):
        return None
    try:
        parts = urlsplit(url)
    except ValueError:
        return None
    if not parts.hostname or parts.scheme not in {"http", "https"}:
        return None
    host = parts.hostname.lower()
    if host in ACADEMIC_HOSTS or host.endswith(".acm.org"):
        return None
    query = urlencode([
        (key, value) for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.casefold().startswith("utm_") and key.casefold() not in {
            "trk", "gclid", "dclid", "fbclid", "msclkid", "mc_cid", "mc_eid", "mkt_tok",
        }
    ])
    path = parts.path.rstrip("/") or "/"
    if host == "github.com":
        path = path.removesuffix(".git")
    return urlunsplit((parts.scheme, host, path, query, ""))


def read_rows(path):
    if not path.is_file():
        return []
    with path.open(newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def inline_destination(text, start):
    depth = 1
    for position in range(start, len(text)):
        character = text[position]
        if character in "\r\n":
            return None
        if character == "(":
            depth += 1
        elif character == ")":
            depth -= 1
            if depth == 0:
                destination = text[start:position].strip()
                return destination.split()[0].strip("<>") if destination else None
    return None


def note_urls(text):
    for match in LINK.finditer(text):
        if url := inline_destination(text, match.end()):
            yield url


def main():
    rows = {row["url"]: row for row in read_rows(QUEUE) if canonical_url(row["url"])}
    discovered = {}
    summaries = {}
    full_summaries = set()
    edges = set()
    adjacency = defaultdict(set)
    seed_depths = dict.fromkeys(SEEDS, 0)

    def alias(left, right):
        adjacency[left].add((right, 0))
        adjacency[right].add((left, 0))

    def add_reference(source, raw_url, relation):
        url = canonical_url(raw_url)
        if url is not None and source != url:
            discovered.setdefault(url, set()).add(source)
            edges.add((source, url, relation))
            adjacency[source].add((url, 1))

    for note in sorted((ROOT / "notes").rglob("*.md")):
        document = note.read_text()
        note_path = str(note.relative_to(ROOT))
        resource = URL_LINE.search(document)
        source = resource.group(1) if resource else note_path
        if resource and (url := canonical_url(source)):
            scope = READING_SCOPE.search(document) if note_path.startswith("notes/web/sol/") else None
            if scope and scope[1] in FULL_REVIEW_SCOPES:
                full_summaries.add(url)
                summaries[url] = note_path
            elif url not in full_summaries:
                summaries[url] = note_path
            source = url
        if resource:
            alias(source, note_path)
            if "/tree/" in source and source.startswith("https://github.com/"):
                alias(source.split("/tree/")[0], source)
        if note_path == "notes/papers/frontier.md":
            for line in document.splitlines():
                if line.startswith("## "):
                    source = f"notes/papers/{line[3:].strip()}.md"
                if line.startswith("- [") and ") — " in line:
                    _, target = line.split(") — ", 1)
                    for raw_url in note_urls(target):
                        add_reference(source, raw_url, "bibliography")
            continue
        for raw_url in note_urls(document):
            add_reference(source, raw_url, "linked from note")
        for target in re.findall(r"\]\(([^\s:)]+\.md)\)", document):
            linked = (note.parent / target).resolve()
            if linked.is_file() and linked.is_relative_to(ROOT):
                adjacency[source].add((str(linked.relative_to(ROOT)), 1))
    for row in read_rows(REFERENCES):
        source = row["source"]
        if row.get("source_depth"):
            depth = int(row["source_depth"])
            if depth < 0:
                raise ValueError(f"Negative verified source depth for {source}")
            seed_depths[source] = min(seed_depths.get(source, depth), depth)
            if canonical := canonical_url(source):
                alias(source, canonical)
        add_reference(source, row["target"], row["relation"])
    exclusions = citation_exclusions(ROOT / "crawl/excluded-citations.tsv")
    excluded_targets = {canonical_url(target) or target for _, target, _, _ in exclusions if target}
    redirect_scope = {row["url"]: row for row in read_rows(ROOT / "webcrawl/extracted/redirect-source-scope.tsv")}
    unavailable_sources = set()
    documents = ROOT / "webcrawl/extracted/documents.tsv"
    if redirect_scope and (documents.is_file() or manifest_path(documents).is_file()):
        for document in citation_rows(documents):
            url = document["url"]
            scope = redirect_scope.get(url)
            if scope and scope["source_sha256"] == document["fingerprint"]:
                unavailable_sources.add(url)
                note = scope["old_scope_note"]
                archived_note = scope["review_disposition"] in {"historical note archived", "unpublished scope note archived"}
                if note and archived_note and not (ROOT / note).is_file():
                    unavailable_sources.add(note)
    for row in rows.values():
        if row["summary"] in unavailable_sources:
            row["summary"] = ""
            if row["status"] == "summarized":
                row["status"] = "pending"
    graph = ROOT / "graph/citations.tsv"
    if graph.is_file() or manifest_path(graph).is_file():
        for row in citation_rows(graph):
            if "citing_note" not in row or not row.get("target") or row.get("relation") == "unresolved citation":
                continue
            target = canonical_url(row["target"]) or row["target"]
            if citation_key(row) in exclusions:
                continue
            if (row["citing_note"] in unavailable_sources
                    and row["relation"] in {"document hyperlink", "printed document reference"}):
                excluded_targets.add(target)
                continue
            adjacency[row["citing_note"]].add((target, 1))
    depths = dict(seed_depths)
    pending = deque(seed_depths)
    while pending:
        source = pending.popleft()
        for target, distance in adjacency[source]:
            depth = depths[source] + distance
            if target not in depths or depth < depths[target]:
                depths[target] = depth
                pending.append(target)
    # Discard stored shortcuts through excluded rows while retaining any alternate route.
    affected = set(excluded_targets)
    pending = deque(excluded_targets)
    while pending:
        source = pending.popleft()
        for target, _ in adjacency[source]:
            if target not in affected:
                affected.add(target)
                pending.append(target)
    for url in rows.keys() & affected:
        rows[url]["depth"] = depths.get(url, "")
    with EDGES.open("w", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "target", "relation"))
        writer.writerows(sorted(edges))
    for url in sorted(discovered.keys() | summaries.keys()):
        row = rows.setdefault(url, dict(url=url, status="pending", summary="", cited_by=""))
        row["depth"] = depths.get(url, row.get("depth", ""))
        row["cited_by"] = " | ".join(sorted(discovered.get(url, ())))
        if url in summaries:
            row["status"] = "summarized"
            row["summary"] = summaries[url]
    with QUEUE.open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows[url] for url in sorted(rows))


if __name__ == "__main__":
    main()
