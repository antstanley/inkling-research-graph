"""Record depth-first paths through reviewed documents alongside the breadth-first queue."""

import argparse
import csv
from functools import cache
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from extract import MAX_DEPTH, crawl_host, navigation_link, open_database
from public_fetch import referral_restriction, validate_url
from update import ROOT, canonical_url

TRACK = ROOT / "webcrawl/extracted/depth-first.tsv"
FRONTIER = ROOT / "webcrawl/extracted/depth-first-frontier.tsv"
ATTEMPTS = ROOT / "webcrawl/extracted/depth-first-attempts.tsv"
FIELDS = ("chain", "position", "url", "known_shortest_depth", "referrer", "locator", "anchor", "review_note")
SEED_CHAIN = (
    ("https://github.com/Eriskii/erisinky", "", "", "notes/github/erisinky.md"),
    ("https://github.com/Eriskii/inkling-ikv", "The Inference Paradigm: Two Independent Levers", "inkling-ikv", "notes/github/inkling-ikv.md"),
    ("https://eriskii.net/research/inkling-ikv", "inkling-ikv", "Pre-Processed KV Cartridges & Sparse Paging ( eriskii.net/research/inkling-ikv )", "notes/article/inkling-ikv.md"),
    ("https://arxiv.org/abs/2604.03143", "how-did-we-get-here", "TokenDance", "notes/papers/tokendance.md"),
    ("https://github.com/openclaw/openclaw", "https://arxiv.org/html/2604.03143v1#bib.bib24", "OpenClaw contributors (2026)", "notes/web/openclaw.md"),
)
ACADEMIC_DEPTHS = {"https://arxiv.org/abs/2604.03143": 1}


def normalize(url):
    return canonical_url(url) or url


def notes_by_url():
    notes = {}
    for path in sorted((ROOT / "notes").rglob("*.md")):
        body = path.read_text(encoding="utf-8")
        match = re.search(r"^resource: (https?://\S+)", body, re.M)
        if match:
            notes[normalize(match[1])] = str(path.relative_to(ROOT))
    return notes


def shortest_depth(db, url):
    entry = db.execute("SELECT depth FROM documents WHERE url=?", (url,)).fetchone()
    return int(entry["depth"]) if entry else ACADEMIC_DEPTHS.get(url, "")


def load_chain():
    with TRACK.open(newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def prior_paths():
    grouped = {}
    if ATTEMPTS.is_file():
        with ATTEMPTS.open(newline="") as source:
            for row in csv.DictReader(source, delimiter="\t"):
                grouped.setdefault(row["chain"], []).append(row)
    return list(grouped.values())


def archive_branch(chain):
    add_header = not ATTEMPTS.is_file()
    with ATTEMPTS.open("a", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        if add_header:
            writer.writeheader()
        writer.writerows(
            dict(row) | {"review_note": ""} if referral_restriction(row["url"]) else row
            for row in chain
        )


def citation_prefix(chain):
    for position, row in enumerate(chain[1:], 1):
        if (referral_restriction(row["url"])
                or navigation_link(row["url"], row["anchor"], row["locator"])):
            archive_branch(chain)
            name = f"technical-{len(prior_paths()) + 1}"
            return [dict(item) | {"chain": name} for item in chain[:position]]
    return chain


def visited_successors(db, prefix, paths):
    prefix_urls = [identity(db, row["url"]) for row in prefix]
    blocked = set()
    for path in paths:
        if len(path) <= len(prefix):
            continue
        former = [identity(db, row["url"]) for row in path[:len(prefix)]]
        if former == prefix_urls:
            blocked.add(identity(db, path[len(prefix)]["url"]))
    return blocked


def retrieval_state(db, url, cooldowns):
    row = db.execute("SELECT status, retry_at FROM documents WHERE url=?", (url,)).fetchone()
    if row is None:
        return "", 0
    status = row["status"]
    host = crawl_host(urlsplit(url).hostname)
    ready_at = max(row["retry_at"], cooldowns.get(host, 0)) if status in {"pending", "retry"} else 0
    return status, ready_at


def path_candidates(db, chain, notes, archive, cooldowns=None):
    used = {identity(db, row["url"]) for row in chain}
    tried = visited_successors(db, chain, archive)
    checked = set()
    choices = []
    if cooldowns is None:
        cooldowns = dict(db.execute("SELECT host, retry_at FROM host_cooldowns"))
    for edge in sorted(outgoing(db, chain[-1]["url"]), key=technical_rank):
        target = edge["target"]
        key = identity(db, target)
        if key in used or key in tried or key in checked:
            continue
        checked.add(key)
        note = reviewed_note(db, notes, target)
        status, ready_at = retrieval_state(db, target, cooldowns)
        if note or status in {"pending", "retry", "extracted"}:
            choices.append(dict(edge) | {"retrieval_state": status or "reviewed", "review_note": note, "ready_at": ready_at})
    return choices


def save_chain(db, chain, notes):
    for row in chain:
        row["known_shortest_depth"] = shortest_depth(db, row["url"])
        row["review_note"] = reviewed_note(db, notes, row["url"]) or row["review_note"]
    with TRACK.open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(chain)
    paths = [*prior_paths(), chain]
    fieldnames = ("chain", "source_position", "source", "target", "target_fragment", "locator", "anchor", "status")
    with FRONTIER.open("w", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(fieldnames)
        for path in paths:
            seen = {identity(db, row["url"]) for row in path}
            for row in path:
                for edge in outgoing(db, row["url"]):
                    target = edge["target"]
                    state = "already on path" if identity(db, target) in seen else "frontier"
                    writer.writerow((row["chain"], row["position"], row["url"], target, edge["fragment"],
                                     edge["locator"], edge["anchor"], state))


def identity(db, url):
    row = db.execute("SELECT effective_url FROM documents WHERE url=?", (url,)).fetchone()
    key = normalize(row["effective_url"] or url) if row else normalize(url)
    if urlsplit(key).hostname == "docs.openclaw.ai":
        return key.removesuffix(".md")
    return key


def reviewed_note(db, notes, url):
    if url in notes:
        return notes[url]
    return notes.get(identity(db, url), "")


def initialize(db):
    if TRACK.exists():
        return
    chain = []
    for position, (url, locator, anchor, note) in enumerate(SEED_CHAIN):
        assert (ROOT / note).is_file()
        chain.append(dict(chain="technical", position=position, url=url, known_shortest_depth=shortest_depth(db, url),
                          referrer=chain[-1]["url"] if chain else "", locator=locator, anchor=anchor, review_note=note))
    save_chain(db, chain, notes_by_url())


def outgoing(db, url):
    rows = db.execute("""
        SELECT target, fragment, anchor, locator FROM links WHERE source=? AND kind IN ('web','academic')
        ORDER BY target, locator, anchor
    """, (url,))
    return [
        row for row in rows
        if not referral_restriction(row["target"])
        and not navigation_link(row["target"], row["anchor"], row["locator"])
    ]


def append(db, chain, notes, edge):
    parent = chain[-1]
    if not (parent["review_note"] or reviewed_note(db, notes, parent["url"])):
        raise ValueError("Review the source before choosing a child")
    position = int(parent["position"]) + 1
    if position > MAX_DEPTH:
        raise ValueError(f"Depth-first path reached {MAX_DEPTH} hops. Outgoing citations remain in the frontier.")
    target = edge["target"]
    if identity(db, target) in {identity(db, row["url"]) for row in chain}:
        raise ValueError("The target would repeat a document on the current path")
    note = reviewed_note(db, notes, target)
    if not note:
        raise ValueError("Review the cited document before adding it to the path")
    chain.append(dict(chain=parent["chain"], position=position, url=target,
                      known_shortest_depth=shortest_depth(db, target), referrer=parent["url"],
                      locator=edge["locator"], anchor=edge["anchor"], review_note=note))


def technical_rank(edge):
    target = edge["target"]
    location = urlsplit(target)
    terms = f"{target} {edge['anchor']}".lower()
    preferred = len(re.findall(r"architecture|config|cache|model|gateway|provider|session|agent|pipeline|memory|context|inference|runtime|sandbox|protocol", terms))
    endpoint_reference = location.path.startswith(("/api/reference/", "/api/docs/api-reference/"))
    return (location.hostname != "docs.openclaw.ai", endpoint_reference, -preferred, target)


def extend_reviewed(db, chain, notes):
    remaining = MAX_DEPTH - int(chain[-1]["position"])
    if remaining <= 0:
        return
    seen = {identity(db, row["url"]) for row in chain}
    starting_host = urlsplit(chain[-1]["url"]).hostname
    best = []
    explored = 0

    @cache
    def candidates(url):
        options = []
        checked = set()
        for edge in sorted(outgoing(db, url), key=technical_rank):
            target = edge["target"]
            key = identity(db, target)
            if key in checked or not reviewed_note(db, notes, target):
                continue
            if urlsplit(target).hostname != starting_host:
                continue
            options.append((edge, key))
            checked.add(key)
        return options

    def search(url, visited, path):
        nonlocal best, explored
        explored += 1
        if len(path) > len(best):
            best = path
        if len(path) == remaining or len(best) == remaining or explored >= 20_000:
            return
        for edge, key in candidates(url):
            if key in visited:
                continue
            search(edge["target"], visited | {key}, [*path, edge])
            if len(best) == remaining or explored >= 20_000:
                break

    visited = visited_successors(db, chain, prior_paths())
    search(chain[-1]["url"], seen | visited, [])
    for edge in best:
        append(db, chain, notes, edge)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True)
    parser.add_argument("command", choices=("init", "extend-reviewed", "candidates", "append", "backtrack", "snapshot"))
    parser.add_argument("target", nargs="?")
    args = parser.parse_args()
    with open_database(args.db) as db:
        initialize(db)
        chain = load_chain()
        notes = notes_by_url()
        parent = chain[-1]
        if args.command == "extend-reviewed":
            chain = citation_prefix(chain)
            extend_reviewed(db, chain, notes)
        elif args.command == "append":
            if not args.target:
                parser.error("append requires the cited target URL")
            _, _, target = validate_url(args.target)
            edge = next((row for row in outgoing(db, parent["url"]) if row["target"] == normalize(target)), None)
            if edge is None:
                raise ValueError("The source body did not cite this document")
            append(db, chain, notes, edge)
        elif args.command == "backtrack":
            archive = prior_paths()
            paths = [*archive, chain]
            prefix = next((chain[:size] for size in range(len(chain) - 1, len(SEED_CHAIN) - 1, -1)
                           if path_candidates(db, chain[:size], notes, paths)), None)
            if prefix is None:
                print(json.dumps({"backtracked": False, "position": parent["position"]}))
                return
            archive_branch(chain)
            branch_name = f"technical-{len(paths) + 1}"
            chain = [dict(row) | {"chain": branch_name} for row in prefix]
            save_chain(db, chain, notes)
            print(json.dumps({"backtracked": True, "position": chain[-1]["position"], "branch": branch_name}))
            return
        elif args.command == "candidates":
            cooldowns = dict(db.execute("SELECT host, retry_at FROM host_cooldowns"))
            status, ready_at = retrieval_state(db, parent["url"], cooldowns)
            candidates = path_candidates(db, chain, notes, prior_paths(), cooldowns)
            print(json.dumps({"position": parent["position"], "max_depth": MAX_DEPTH, "leaf": parent["url"],
                              "leaf_retrieval_state": status, "leaf_ready_at": ready_at, "candidates": candidates}))
            return
        save_chain(db, chain, notes)
        print(f"Verified path ledger has {len(chain)} documents and {len(chain) - 1} hops")


if __name__ == "__main__":
    main()
