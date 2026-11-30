---
type: document
title: "86854 – Segfault / invalid read in GooString::GooString / PSOutputDev::setupFont when using pdftops"
resource: https://bugs.freedesktop.org/show_bug.cgi?id=86854
description: Findings from the retrieved public document.
source_sha256: 329de27a326291b992c6a12bd8d4d59653de1ffca143c9b06e6278eda723e0be
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Bugzilla report records a crash in Poppler's pdftops during font setup, with Valgrind reporting a four-byte invalid read in the GooString constructor. [Primary source](https://bugs.freedesktop.org/show_bug.cgi?id=86854)
- The reporter attributes discovery of the pdftops crash to the American Fuzzy Lop fuzzer. [Primary source](https://bugs.freedesktop.org/show_bug.cgi?id=86854)
