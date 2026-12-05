---
type: document
title: "mupdf: use-after-free in pdf_to_num (pdf-object.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2016/09/22/mupdf-use-after-free-in-pdf_to_num-pdf-object-c/
description: Findings from the retrieved public document.
source_sha256: 31980b54fb1017cc4c583792ce36350eb1260c33994c89305727e582d3468e8b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report says fuzz testing MuPDF through mutool uncovered a heap use-after-free in pdf_to_num. [Primary source](https://blogs.gentoo.org/ago/2016/09/22/mupdf-use-after-free-in-pdf_to_num-pdf-object-c/)
- The report identifies MuPDF 1.9a as affected and MuPDF 1.10 as the release that fixed the issue. [Primary source](https://blogs.gentoo.org/ago/2016/09/22/mupdf-use-after-free-in-pdf_to_num-pdf-object-c/)
