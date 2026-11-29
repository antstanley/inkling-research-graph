"""Read visible Word body text, table rows, notes and external hyperlinks."""

import re
from xml.etree import ElementTree
from zipfile import BadZipFile, ZipFile

DOCX_MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
RELATIONSHIP_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
MAX_XML_BYTES = 16_000_000
PRINTED_URL = re.compile(r"""https?://[^\s<>"\[\]]+""")


def word_text(element):
    raw = []
    for item in element.iter():
        if item.tag == WORD + "t":
            raw.append(item.text or "")
        elif item.tag in {WORD + "tab", WORD + "br", WORD + "cr"}:
            raw.append(" ")
    return " ".join("".join(raw).split())


def document_blocks(element):
    for child in element:
        if child.tag == WORD + "p":
            yield word_text(child)
        elif child.tag == WORD + "tbl":
            for row in child.findall(WORD + "tr"):
                yield " ".join(
                    " ".join(document_blocks(cell))
                    for cell in row.findall(WORD + "tc")
                ).strip()
        else:
            yield from document_blocks(child)


def read_xml(archive, name):
    entry = archive.getinfo(name)
    if entry.file_size > MAX_XML_BYTES:
        raise ValueError("Word XML exceeded the extraction size limit")
    with archive.open(entry) as stream:
        return ElementTree.parse(stream).getroot()


def docx_content(path):
    passages, links = [], []
    try:
        with ZipFile(path) as archive:
            entries = set(archive.namelist())
            for part, label in (("document", "Word body"), ("footnotes", "Word footnotes"),
                                ("endnotes", "Word endnotes")):
                name = f"word/{part}.xml"
                if name not in entries and part != "document":
                    continue
                contents = read_xml(archive, name)
                passages.extend(item for item in document_blocks(contents) if item)
                relationships = f"word/_rels/{part}.xml.rels"
                urls = {
                    item.get("Id"): item.get("Target")
                    for item in read_xml(archive, relationships)
                    if item.get("TargetMode") == "External"
                    and (item.get("Type") or "").endswith("/hyperlink")
                } if relationships in entries else {}
                for number, paragraph in enumerate(contents.iter(WORD + "p"), 1):
                    locator = f"{label} paragraph {number}"
                    for hyperlink in paragraph.iter(WORD + "hyperlink"):
                        if target := urls.get(hyperlink.get(RELATIONSHIP_ID)):
                            links.append((target, word_text(hyperlink) or "Word hyperlink", locator))
                    for target in PRINTED_URL.findall(word_text(paragraph)):
                        target = target.rstrip(".,;:")
                        while target.endswith(")") and target.count(")") > target.count("("):
                            target = target[:-1]
                        links.append((target, "URL printed in document", locator))
    except (BadZipFile, ElementTree.ParseError, KeyError, RuntimeError) as exc:
        raise ValueError("Word publisher text or hyperlink data could not be read") from exc
    return passages, links
