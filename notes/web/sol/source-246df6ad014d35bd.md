---
type: document
title: "lrzip: heap-based buffer overflow write in read_1g (stream.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/05/07/lrzip-heap-based-buffer-overflow-write-in-read_1g-stream-c/
description: Findings from the retrieved public document.
source_sha256: eaf56d9f0dee4e72e7a117ce781cb782200f4c06fc64a335249176cd3461bdd8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The advisory identifies lrzip 0.631 as affected by CVE-2017-8844 and lists no fixed version. [Primary source](https://blogs.gentoo.org/ago/2017/05/07/lrzip-heap-based-buffer-overflow-write-in-read_1g-stream-c/)
- The advisory's AddressSanitizer trace reports an eight-byte write immediately past a three-byte heap allocation during decompression. [Primary source](https://blogs.gentoo.org/ago/2017/05/07/lrzip-heap-based-buffer-overflow-write-in-read_1g-stream-c/)
