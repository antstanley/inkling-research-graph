---
type: document
title: "lrzip: invalid memory read in lzo_decompress_buf (stream.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/05/07/lrzip-invalid-memory-read-in-lzo_decompress_buf-stream-c/
description: Findings from the retrieved public document.
source_sha256: 71027b55902674c087100859be998e2c9e6884b9f2a0cb386f4eabe11a28f2dc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report identifies lrzip as a compression utility designed for large files. [Primary source](https://blogs.gentoo.org/ago/2017/05/07/lrzip-invalid-memory-read-in-lzo_decompress_buf-stream-c/)
- The report documents an AddressSanitizer segmentation fault caused by an invalid memory read during decompression in lrzip 0.631. [Primary source](https://blogs.gentoo.org/ago/2017/05/07/lrzip-invalid-memory-read-in-lzo_decompress_buf-stream-c/)
