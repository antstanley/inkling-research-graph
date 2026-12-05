---
type: document
title: "mupdf: use-after-free in fz_subsample_pixmap (pixmap.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/02/09/mupdf-use-after-free-in-fz_subsample_pixmap-pixmap-c/
description: Findings from the retrieved public document.
source_sha256: 77bae4d394f344b447df9cc4f4fd34c5fea3dda2d132adc4547a0a86b6cd10b5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report says fuzz testing with mutool uncovered a heap use-after-free in MuPDF's pixmap subsampling function. [Primary source](https://blogs.gentoo.org/ago/2017/02/09/mupdf-use-after-free-in-fz_subsample_pixmap-pixmap-c/)
- The advisory identifies MuPDF 1.10a as affected by CVE-2017-7264 and lists 1.11 as the fixed version. [Primary source](https://blogs.gentoo.org/ago/2017/02/09/mupdf-use-after-free-in-fz_subsample_pixmap-pixmap-c/)
