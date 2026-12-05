"""Export primary-source bibliography records for published expanded notes."""

import argparse
import csv
import fcntl
import json
import tempfile
from hashlib import sha256
from html import unescape
from os.path import relpath
from pathlib import Path
import re
import subprocess
import sys

from pdf_pages import SCOPED_PDF_REVIEW, pdf_page_bounds, split_physical_pages
from summary_worker import PMC_ARTICLE

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from webcrawl.citation_table import citation_rows, manifest_path, publish_table

VERSIONED_URL = re.compile(r"^resource: (https://arxiv\.org/html/(\d{4}\.\d{4,5})v\d+)$", re.M)
BIB_ITEM = re.compile(r'<li id="([A-Za-z0-9_.:-]+)" class="ltx_bibitem\b[^"]*">(.*?)</li>', re.S)
PMC_BIB_ITEM = re.compile(r'<li\s+id="([A-Za-z0-9_.:-]+)"[^>]*>\s*<span class="label">(.*?)</span>\s*<cite>(.*?)</cite>(.*?)</li>', re.S)
ARXIV_ID = re.compile(r"\b(\d{2}(?:0[1-9]|1[0-2])\.\d{4,5})(?:v\d+)?\b")
HREF = re.compile(r'href="(https?://[^"]+)"')
RESOURCE = re.compile(r"^resource: (https://[^\s]+)$", re.M)
SOURCE_HASH = re.compile(r"^source_sha256: ([a-f0-9]{64})$", re.M)
SCOPE = re.compile(r"^review_scope: (.+)$", re.M)
TITLE = re.compile(r"^title: (.+)$", re.M)
PDF_REF = re.compile(r"https://(?:doi\.org/\s*10\.\d{4,9}/[^\s,;]+|arxiv\.org/(?:abs|pdf)/\d{4}\.\d{4,5}(?:v\d+)?)")
PDF_ARXIV = re.compile(r"\barxiv:\s*(\d{4}\.\d{4,5})(?:v\d+)?\b", re.I)
PDF_ARXIV_DOI_FRAGMENT = re.compile(
    r"https://doi\.org/10\.48550/arxiv(?:\.\d{1,4}(?:\.\d{1,3})?|\.\d{4}\.\d{4,5}(?:v\d+)?-[a-z-]+)?",
    re.I,
)
PDF_WRAPPED_ARXIV_DOI = re.compile(r"https://doi\.org/\s*10\.48550/arxiv\s*\.\s*(\d{4})\s*\.\s*(\d{4,5})(v\d+)?(?!\d)", re.I)
PDF_ACL_DOI_FRAGMENT = re.compile(r"https://doi\.org/10\.18653/v1/[0-9]{4}(?:\.[a-z][a-z0-9]*(?:-[a-z0-9]*)*)?", re.I)
PDF_WRAPPED_ACL_DOI = re.compile(
    r"(?P<prefix>https://doi\.org/\s*10\.18653/v1/[0-9]{4})\s*\.\s*"
    r"(?P<series>[a-z][a-z0-9]*(?:-\s*[a-z0-9]+)+)\.(?P<article>[0-9]+)(?![a-z0-9_-])",
    re.I,
)
PDF_HEADING = re.compile(r"^(?:\d+(?:\.\d+)*\s+)?(?:references|bibliography)\s*$", re.I | re.M)
PDF_APPENDIX = re.compile(r"^(?:appendix\b|acknowledgments?\b|[A-Z] (?:additional|ablations?|example|implementation|experiments?|supplementary)\b)", re.I)
PDF_NUMBER = re.compile(r"(?<!\S)\[(\d{1,4})\]\s+(?=[A-Z])")
PDF_DOTTED_NUMBER = re.compile(r"(?<!\S)([1-9]\d{0,3})\.\s+(?=[A-Z][\w'’ -]{1,60},\s*[A-Z]\.)")
PDF_LINK = re.compile(r"https?://[^\s<>()]+")
PDF_LINK_LIGATURES = str.maketrans({"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl", "ﬅ": "st", "ﬆ": "st"})
PDF_LINK_SEQUENCE = re.compile(r"\s*1\.\s+https?://\S+\s+2\.\s+https?://\S+\s+3\.\s+https?://")
PDF_LINE_DOTTED_NUMBER = re.compile(r"^([1-9]\d{0,3})\.[ \t]+(?=[A-Z]|https?://)", re.M)
PDF_DOTTED_END = re.compile(r"^(?:Supplement\.|Acknowledg(?:e)?ments[.:]|Publisher['’]s Note)(?:\s|$)", re.I)
PDF_AUTHOR_YEAR = re.compile(r"^[A-Z][^\n]{3,360}?\b(?:19|20)\d{2}[a-z]?\s*[.)]\s+\w")
PROCEEDINGS_PDF = re.compile(r"https://(?:www\.)?proceedings\.com/content/\d{3}/(\d{6}-\d{4})open\.pdf")
PDF_FOLIO = re.compile(r"\d+(?:\s+\d+)*")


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


def extract_pmc(html):
    for anchor, label, entry, links in PMC_BIB_ITEM.findall(html):
        rendered = plain(entry)
        urls = [unescape(url) for url in HREF.findall(entry + links)]
        target = next((url for url in urls if url.startswith("https://doi.org/")), "")
        yield anchor, plain(label), target or identifier(rendered), rendered


def pdf_text(source, *options):
    result = subprocess.run(
        ["pdftotext", "-enc", "UTF-8", *options, str(source), "-"],
        capture_output=True, timeout=30, check=False,
    )
    if result.returncode == 0 and len(result.stdout) <= 3_000_000:
        return result.stdout.decode("utf-8", errors="replace")


def pdf_lines(text, footer=None):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if footer is not None:
        # The archive adds its own DOI next to the page numbers.
        for index in range(len(lines) - 1, -1, -1):
            if footer.fullmatch(lines[index]):
                return lines[:index]
            if not PDF_FOLIO.fullmatch(lines[index]):
                break
    return lines


def proceedings_reference_lines(source, page, text, doi, footer):
    lines = pdf_lines(text, footer)
    if doi is None or text.count(doi) != 1 or not any(doi in line for line in lines):
        return lines
    # Extraction can move a footer before a column or attach it to a formula.
    layout = pdf_text(source, "-layout", "-f", str(page), "-l", str(page)) or ""
    if layout.count(doi) != 1:
        return lines
    layout_lines = pdf_lines(layout)
    positioned = len(pdf_lines(layout, footer)) < len(layout_lines) or any(
        footer.fullmatch(line) and str(page) in line.split()
        for line in layout_lines
    ) or any(
        footer.fullmatch(column)
        for line in layout_lines[-12:] if doi in line and line != doi
        for column in re.split(r"[ \t]{16,}", line)
    )
    if not positioned:
        ordered = pdf_text(source, "-raw", "-f", str(page), "-l", str(page)) or ""
        positioned = ordered.count(doi) == 1 and len(pdf_lines(ordered, footer)) < len(pdf_lines(ordered))
    if positioned:
        return [part for line in lines if (part := line.replace(doi, "").strip())]
    return lines


def layout_author_year_entries(source, page, footer=None):
    text = pdf_text(source, "-layout", "-f", str(page), "-l", str(page))
    lines = pdf_lines(text or "", footer)
    heading = next((index for index, line in enumerate(lines) if PDF_HEADING.fullmatch(line)), None)
    if heading is None:
        return []
    lines = lines[heading + 1:]
    if lines and lines[-1].isdigit():
        lines.pop()
    starts = [index for index, line in enumerate(lines) if PDF_AUTHOR_YEAR.match(line)]
    if len(starts) < 2:
        return []
    return [" ".join(lines[start:end]) for start, end in zip(starts, starts[1:] + [len(lines)])]


def sequential_labels(matches, start):
    entries = []
    for match in matches:
        if int(match[1]) == start + len(entries):
            entries.append(match)
    return entries


def extract_pdf(source, layout=False, resource="", page_range=None):
    match = PROCEEDINGS_PDF.fullmatch(resource)
    doi = None
    footer = None
    if match:
        doi = f"https://doi.org/10.52202/{match[1]}"
        footer = re.compile(rf"(?:\d+[ \t]+)?{re.escape(doi)}(?:[ \t]+\d+)?")
    first, last = pdf_page_bounds(source, page_range)
    selected = ["-f", str(first), "-l", str(last)] if page_range else []
    options = ["-layout"] if layout else []
    text = pdf_text(source, *options, *selected)
    if text is None:
        return
    heading = PDF_HEADING.search(text)
    if heading and PDF_LINK_SEQUENCE.match(text, heading.end()):
        # Content order keeps URL-only numbered references on their own lines.
        ordered = pdf_text(source, "-raw", *selected)
        ordered_heading = PDF_HEADING.search(ordered or "")
        if ordered_heading and PDF_LINK_SEQUENCE.match(ordered, ordered_heading.end()):
            text, layout, options = ordered, False, ["-raw"]
    pages = None if layout else split_physical_pages(text, last - first + 1)
    if pages is None:
        # Reading order keeps references in separate columns from merging.
        options = [] if layout else options
        pages = (pdf_text(source, *options, "-f", str(page), "-l", str(page), "-nopgbrk")
                 for page in range(first, last + 1))
    bibliography = False
    next_dotted_label = 1
    for number, body in enumerate(pages, first):
        if body is None:
            return
        heading = PDF_HEADING.search(body)
        if heading:
            bibliography = True
            next_dotted_label = 1
            body = body[heading.end():]
        if not bibliography:
            continue
        lines = proceedings_reference_lines(source, number, body, doi, footer)
        if not heading and lines and PDF_APPENDIX.match(lines[0]):
            break
        page = f"page={number}"
        flattened = " ".join(lines)
        entry_source = flattened
        numbered = list(PDF_NUMBER.finditer(flattened))
        dotted = False
        if not numbered:
            dotted_entries = sequential_labels(PDF_DOTTED_NUMBER.finditer(flattened), next_dotted_label)
            end = next((index for index, line in enumerate(lines) if PDF_DOTTED_END.match(line)), len(lines))
            dotted_lines = lines[:end]
            if dotted_lines and dotted_lines[-1].isdigit():
                dotted_lines.pop()
            line_source = "\n".join(dotted_lines)
            line_entries = sequential_labels(PDF_LINE_DOTTED_NUMBER.finditer(line_source), next_dotted_label)
            if len(line_entries) > len(dotted_entries) and (next_dotted_label > 1 or len(line_entries) >= 3):
                dotted_entries, entry_source = line_entries, line_source
            if dotted_entries and (next_dotted_label > 1 or len(dotted_entries) > 1):
                numbered = dotted_entries
                next_dotted_label += len(dotted_entries)
                dotted = True
        assigned = set()
        for index, item in enumerate(numbered):
            end = numbered[index + 1].start() if index + 1 < len(numbered) else len(entry_source)
            entry = " ".join(entry_source[item.end():end].split())
            standalone_link = dotted and PDF_LINK.fullmatch(entry)
            if len(entry) > 30 or standalone_link:
                if standalone_link:
                    target = entry.translate(PDF_LINK_LIGATURES).rstrip(".:")
                    if PDF_ACL_DOI_FRAGMENT.fullmatch(target):
                        target = ""
                else:
                    target = identifier(entry)
                if target:
                    assigned.add(target)
                label = f"{item[1]}." if dotted else f"[{item[1]}]"
                yield page, label, target, entry[:450]
        if not numbered:
            author_year_entries = [line for line in lines if PDF_AUTHOR_YEAR.match(line)]
            if heading and any(len(entry) > 450 for entry in author_year_entries):
                layout_entries = layout_author_year_entries(source, number, footer)
                if len(layout_entries) > len(author_year_entries):
                    author_year_entries = layout_entries
            for full_entry in author_year_entries:
                # A merged line can contain several citation targets. Assign a
                # target only when the entry falls within the export limit.
                entry = full_entry[:450]
                target = identifier(entry) if len(full_entry) <= 450 else ""
                if target:
                    assigned.add(target)
                yield page, "", target, entry
        targets = dict.fromkeys(
            [target for match in PDF_REF.finditer(flattened) if (target := pdf_reference_target(match))]
            + ["https://arxiv.org/abs/" + match[1] for match in PDF_ARXIV.finditer(flattened)]
        )
        for target in targets:
            if target not in assigned:
                yield page, "", target, target


def pdf_reference_target(match):
    target = re.sub(r"\s+", "", match[0]).rstrip(".:]’)")
    if PDF_ACL_DOI_FRAGMENT.fullmatch(target):
        wrapped = PDF_WRAPPED_ACL_DOI.match(match.string, match.start())
        if wrapped is None:
            return ""
        prefix = "".join(wrapped["prefix"].split())
        series = "".join(wrapped["series"].split())
        return f"{prefix}.{series}.{wrapped['article']}"
    if not PDF_ARXIV_DOI_FRAGMENT.fullmatch(target):
        return target
    wrapped = PDF_WRAPPED_ARXIV_DOI.match(match.string, match.start())
    if wrapped is None:
        return ""
    return f"https://arxiv.org/abs/{wrapped[1]}.{wrapped[2]}{(wrapped[3] or '').lower()}"


def identifier(entry):
    for match in PDF_REF.finditer(entry):
        if target := pdf_reference_target(match):
            return target
    match = PDF_ARXIV.search(entry)
    return "https://arxiv.org/abs/" + match[1] if match else ""


FIELDS = (
    "citing_work", "source_anchor", "citation_label", "target",
    "bibliography_entry", "source_sha256", "review_scope",
)


def export(notes, sources, output, prune=False, update_index=False):
    sources.mkdir(parents=True, exist_ok=True)
    with (sources / ".bibliographies.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        had_flat_table = output.is_file()
        published = export_locked(notes, sources, output, prune)
        if update_index or (had_flat_table and published != output and (notes / "index.md").is_file()):
            notes_index(notes, published)
        return published


def export_locked(notes, sources, output, prune):
    rows = {}
    if output.is_file() or manifest_path(output).is_file():
        for row in citation_rows(output):
            key = row["citing_work"], row["source_anchor"].split("#", 1)[0]
            rows.setdefault(key, []).append([row.get(field, "") for field in FIELDS])
    release = []
    for note in source_notes(notes):
        try:
            content = note.read_text(encoding="utf-8").split("\n---\n", 1)[0]
        except FileNotFoundError:
            continue
        digest = SOURCE_HASH.search(content)
        scope_match = SCOPE.search(content)
        scope = scope_match[1] if scope_match else ""
        if scope.startswith('"'):
            scope = json.loads(scope)
        match = RESOURCE.search(content)
        if not match:
            continue
        url = match[1]
        direct = re.match(r"source-[0-9a-f]{64}", note.stem)
        work = direct[0] if direct else note.stem.split("-", 1)[0]
        key = work, url
        version = VERSIONED_URL.search(content)
        pmc = PMC_ARTICLE.fullmatch(url)
        source = sources / (f"{version[2]}.html" if version else f"{work}.pdf")
        if version:
            pinned = sources / (url.rsplit("/", 1)[-1] + ".html")
            if pinned.is_file():
                source = pinned
        elif pmc:
            source = sources / f"{pmc[1]}.html"
        previous = rows.get(key, [])
        if previous and digest and all(row[5] in ("", digest[1]) for row in previous):
            for row in previous:
                row[5] = digest[1]
                row[6] = scope or row[6]
            if not prune:
                continue
        else:
            previous = []
        if not digest or not source.is_file() or source.is_symlink():
            continue
        try:
            raw = source.read_bytes()
        except FileNotFoundError:
            continue
        if sha256(raw).hexdigest() != digest[1]:
            continue
        if not previous or any(not row[5] for row in previous):
            if version or pmc:
                extract_html = extract_pmc if pmc else extract
                entries = extract_html(raw.decode("utf-8", errors="replace"))
            else:
                scoped = SCOPED_PDF_REVIEW.match(scope)
                page_range = tuple(map(int, scoped.groups())) if scoped else None
                entries = extract_pdf(source, "Text was extracted in page layout order." in scope, url, page_range)
            items = {}
            for anchor, label, target, rendered in entries:
                identity = anchor, label, target or rendered
                items.setdefault(identity, [
                    work, f"{url}#{anchor}", label, target, rendered,
                    digest[1], scope,
                ])
            if not items:
                continue
            rows[key] = list(items.values())
        release.append(source)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".bibliography-", dir=output.parent) as directory:
        staging = Path(directory) / output.name
        with staging.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
            writer.writerow(FIELDS)
            for group in sorted(rows):
                writer.writerows(rows[group])
        published = publish_table(staging, output)
    if prune:
        for source in sorted(set(release)):
            source.unlink(missing_ok=True)
    print(f"Exported {sum(map(len, rows.values()))} bibliography records. "
          f"Released {len(set(release)) if prune else 0} verified source files.")
    return published


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--notes", type=Path, default=Path("notes/expanded"))
    parser.add_argument("--sources", type=Path, default=Path("workers/sources"))
    parser.add_argument("--output", type=Path, default=Path("notes/expanded/citations.tsv"))
    parser.add_argument("--prune-cache", action="store_true",
                        help="Remove verified source cache files after persisting their bibliography")
    parser.add_argument("--update-index", action="store_true",
                        help="Refresh the Markdown index of expanded notes and their coverage")
    args = parser.parse_args()
    export(args.notes, args.sources, args.output, args.prune_cache, args.update_index)


def notes_index(notes, bibliography):
    from summary_worker import atomic_write

    items = ["# Expanded academic notes", ""]
    for note in source_notes(notes):
        try:
            raw = note.read_text(encoding="utf-8").split("\n---\n", 1)[0]
        except FileNotFoundError:
            continue
        title = TITLE.search(raw)
        if not title:
            continue
        name = json.loads(title[1]) if title[1].startswith('"') else title[1]
        name = name.replace("[", "\\[").replace("]", "\\]")
        review_scope = SCOPE.search(raw)
        recorded_scope = review_scope[1].strip('"') if review_scope else ""
        if "\nreviewed_chunks:" in raw or recorded_scope.startswith("Full "):
            scope = "Complete extracted-text review."
        elif recorded_scope.startswith("Selected "):
            scope = "Selected abstract passages." if "abstract" in recorded_scope else "Selected source passages."
        else:
            scope = "Source-linked findings."
        items.append(f"- [{name}]({note.name}) - {scope}")
    items.extend(("", f"[Primary-source bibliography records]({relpath(bibliography, notes)})", ""))
    atomic_write(notes / "index.md", "\n".join(items).encode("utf-8"))


def source_notes(notes):
    return sorted([*notes.glob("W*.md"), *notes.glob("source-*.md")])


if __name__ == "__main__":
    main()
