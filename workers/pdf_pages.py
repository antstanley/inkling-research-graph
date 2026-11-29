"""Distinguish physical PDF page boundaries from extracted form-feed glyphs."""

import re
import subprocess


def physical_page_count(source):
    result = subprocess.run(["pdfinfo", str(source)], capture_output=True, check=True, timeout=30)
    match = re.search(rb"^Pages:[ \t]+([1-9]\d*)[ \t]*$", result.stdout, re.M)
    if not match:
        raise ValueError("PDF page count could not be verified")
    return int(match[1])


def split_physical_pages(text, count):
    boundary = b"\f" if isinstance(text, bytes) else "\f"
    if text.endswith(boundary) and text.count(boundary) == count:
        return text[:-1].split(boundary)
    return None
