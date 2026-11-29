"""Find explicit source URLs and academic identifiers in visible document text."""

import re

URL = re.compile(r"""https?://[^\s<>"`\[\]]+""")
DOI = re.compile(r"\bdoi:\s*(10\.\d{4,9}/[^\s<>\[\]]+)", re.I)
ARXIV = re.compile(r"\barxiv:\s*(\d{4}\.\d{4,5}(?:v\d+)?)(?!\w)", re.I)


def trim_reference(value):
    punctuation = ".,;:"
    end = len(value.rstrip(punctuation))
    excess = value.count(")", 0, end) - value.count("(", 0, end)
    while end and excess > 0 and value[end - 1] == ")":
        excess -= 1
        end -= 1
        while end and value[end - 1] in punctuation:
            end -= 1
    return value[:end]


def printed_references(text, locator):
    for url in URL.findall(text):
        yield trim_reference(url), "URL printed in document", locator
    for identifier in DOI.findall(text):
        yield "https://doi.org/" + trim_reference(identifier), "DOI printed in document", locator
    for identifier in ARXIV.findall(text):
        yield "https://arxiv.org/abs/" + identifier.lower(), "arXiv ID printed in document", locator
