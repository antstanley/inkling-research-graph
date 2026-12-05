"""Distinguish physical PDF page boundaries from extracted form-feed glyphs."""

import re
import subprocess


SCOPED_PDF_REVIEW = re.compile(r"^All extracted text on physical PDF pages ([1-9]\d*)–([1-9]\d*)\.")


def parse_page_range(text):
    match = re.fullmatch(r"([1-9]\d*)-([1-9]\d*)", text)
    if match is None or int(match[1]) > int(match[2]):
        raise ValueError("Expected an inclusive physical PDF page range FIRST-LAST")
    return int(match[1]), int(match[2])


def physical_page_count(source):
    result = subprocess.run(["pdfinfo", str(source)], capture_output=True, check=True, timeout=30)
    match = re.search(rb"^Pages:[ \t]+([1-9]\d*)[ \t]*$", result.stdout, re.M)
    if not match:
        raise ValueError("PDF page count could not be verified")
    return int(match[1])


def pdf_page_bounds(source, page_range):
    count = physical_page_count(source)
    if page_range is None:
        return 1, count
    first, last = page_range
    if not 1 <= first <= last <= count:
        raise ValueError(f"Physical PDF page range must be between 1 and {count}")
    return first, last


def split_physical_pages(text, count):
    boundary = b"\f" if isinstance(text, bytes) else "\f"
    if text.endswith(boundary) and text.count(boundary) == count:
        return text[:-1].split(boundary)
    return None
