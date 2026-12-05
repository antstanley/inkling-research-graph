"""Extract visible PDF text and public URI references without rendering pages."""

import json
import re
import subprocess
import tempfile

from printed_refs import printed_references

MAX_OUTPUT_BYTES = 16_000_000
ACL_DOI_WRAP_SPACE = r"[ \t]*(?:\r?\n[ \t]*)?"
WRAPPED_ACL_DOI = re.compile(
    r"(?P<prefix>\b(?:https?://doi\.org/|doi:[ \t]*)10\.18653/v1/[0-9]{4})"
    rf"{ACL_DOI_WRAP_SPACE}\.{ACL_DOI_WRAP_SPACE}"
    rf"(?P<series>[a-z][a-z0-9]*(?:-{ACL_DOI_WRAP_SPACE}[a-z0-9]+)+)"
    r"\.(?P<article>[0-9]+)(?![a-z0-9_-])",
    re.I,
)


def extracted_output(command):
    with tempfile.TemporaryFile() as output:
        try:
            result = subprocess.run(
                command, stdout=output, stderr=subprocess.DEVNULL, timeout=20, check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise ValueError(f"Unable to run {command[0]}") from exc
        if result.returncode not in ({0, 3} if command[0] == "qpdf" else {0}):
            raise ValueError(f"{command[0]} could not read the PDF")
        output.seek(0)
        data = output.read(MAX_OUTPUT_BYTES + 1)
        if len(data) > MAX_OUTPUT_BYTES:
            raise ValueError(f"{command[0]} exceeded the extraction size limit")
    return data.decode("utf-8", errors="replace")


def pdf_pages(path):
    text = extracted_output(["pdftotext", "-enc", "UTF-8", "-q", str(path), "-"])
    return text.replace("\x00", "").split("\f")


def printed_links(pages):
    for number, page in enumerate(pages, 1):
        # ACL bibliography DOIs can wrap before the series or after its hyphen.
        page = WRAPPED_ACL_DOI.sub(
            lambda match: f"{match['prefix']}.{''.join(match['series'].split())}.{match['article']}",
            page,
        )
        yield from printed_references(page, f"PDF page {number}")


def annotation_links(path):
    data = json.loads(extracted_output([
        "qpdf", "--json=2", "--json-key=pages", "--json-key=qpdf", "--json-stream-data=none", str(path),
    ]))
    objects = data["qpdf"][1]

    def resolve(value):
        if isinstance(value, str):
            return objects.get(f"obj:{value}", {}).get("value")
        return value

    for number, item in enumerate(data["pages"], 1):
        page = resolve(item["object"])
        if not isinstance(page, dict):
            continue
        annotations = resolve(page.get("/Annots", []))
        if not isinstance(annotations, list):
            continue
        for reference in annotations:
            annotation = resolve(reference)
            if not isinstance(annotation, dict) or annotation.get("/Subtype") != "/Link":
                continue
            action = resolve(annotation.get("/A"))
            if not isinstance(action, dict) or action.get("/S") != "/URI":
                continue
            uri = action.get("/URI")
            if isinstance(uri, str) and uri.startswith("u:"):
                yield uri[2:], "PDF link annotation", f"PDF page {number}"
