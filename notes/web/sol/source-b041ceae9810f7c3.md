---
type: document
title: "difflib — Helpers for computing deltas — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/difflib.html
description: Findings from the retrieved public document.
source_sha256: 647d2f03e96e93f00d837d1047b806c6cd840fbeddd9e7b84cacded532c104e6
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- SequenceMatcher finds the longest contiguous match, then recursively compares the portions of both sequences on either side. [Primary source](https://docs.python.org/3/library/difflib.html)
- The documentation gives SequenceMatcher a quadratic worst-case runtime and a linear best-case runtime. [Primary source](https://docs.python.org/3/library/difflib.html)

## Extracted text segment 2

- The difflib diff_bytes function compares byte sequences with unknown or inconsistent encodings and returns the diff as byte lines. [Primary source](https://docs.python.org/3/library/difflib.html)
- SequenceMatcher caches information about the second sequence so it can reuse that information when comparing it against multiple first sequences. [Primary source](https://docs.python.org/3/library/difflib.html)

## Extracted text segment 3

- The example command-line utility uses Python's difflib to compare two files in four output formats. [Primary source](https://docs.python.org/3/library/difflib.html)
- The ndiff report can reconstruct either of the two original files. [Primary source](https://docs.python.org/3/library/difflib.html)
