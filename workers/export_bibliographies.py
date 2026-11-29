"""Export primary-source bibliography records for published expanded notes."""

import argparse
import csv
from html import unescape
from pathlib import Path
import re

VERSIONED_URL = re.compile(r"^resource: (https://arxiv\.org/html/(\d{4}\.\d{4,5})v\d+)$", re.M)
BIB_ITEM = re.compile(r'<li id="([A-Za-z0-9_.:-]+)" class="ltx_bibitem\b[^"]*">(.*?)</li>', re.S)
ARXIV_ID = re.compile(r"\b(\d{4}\.\d{4,5})(?:v\d+)?\b")
HREF = re.compile(r'href="(https?://[^"]+)"')


def plain(html):
    html = re.sub(r"<annotation\b.*?</annotation>", "", html, flags=re.S)
    return " ".join(unescape(re.sub(r"<[^>]*>", "", html)).split())


def extract(html):
    for anchor, fragment in BIB_ITEM.findall(html):
        label = plain(fragment.split('<span class="ltx_bibblock', 1)[0])
        rendered = plain(fragment)
        if label:
            rendered = rendered.removeprefix(label).strip()
        urls = [unescape(url) for url in HREF.findall(fragment)]
        identifier = ARXIV_ID.search(rendered)
        target = next((url for url in urls if url.startswith("https://arxiv.org/abs/")), "")
        if not target and identifier:
            target = "https://arxiv.org/abs/" + identifier[1]
        if not target and urls:
            target = urls[0]
        rendered = rendered.split("Cited by:", 1)[0].strip()
        yield anchor, label, target, rendered


def export(notes, sources, output):
    with output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("citing_work", "source_anchor", "citation_label", "target", "bibliography_entry"))
        seen = set()
        for note in sorted(notes.glob("W*.md")):
            match = VERSIONED_URL.search(note.read_text(encoding="utf-8"))
            if not match:
                continue
            url, arxiv_id = match.groups()
            source = sources / f"{arxiv_id}.html"
            if not source.is_file():
                continue
            html = source.read_text(encoding="utf-8")
            for anchor, label, target, rendered in extract(html):
                key = note.stem, url, anchor
                if key in seen:
                    continue
                seen.add(key)
                writer.writerow((note.stem, f"{url}#{anchor}", label, target, rendered))
    print(f"Exported {len(seen)} bibliography entries")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--notes", type=Path, default=Path("notes/expanded"))
    parser.add_argument("--sources", type=Path, default=Path("workers/sources"))
    parser.add_argument("--output", type=Path, default=Path("notes/expanded/citations.tsv"))
    args = parser.parse_args()
    export(args.notes, args.sources, args.output)


if __name__ == "__main__":
    main()
