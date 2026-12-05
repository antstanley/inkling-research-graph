---
type: document
title: "lame: global-buffer-overflow in II_step_one (layer2.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/06/17/lame-global-buffer-overflow-in-ii_step_one-layer2-c/
description: Findings from the retrieved public document.
source_sha256: 259504e1fc4cc3d0891a544902a6e0bd420c390f15e0717e0ae10d0ea9de3ded
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The advisory reports that AddressSanitizer detected a two-byte read immediately past the global alloc_2 array in LAME 3.99.5 during Layer II decoding. [Primary source](https://blogs.gentoo.org/ago/2017/06/17/lame-global-buffer-overflow-in-ii_step_one-layer2-c/)
- The advisory credits Agostino Sarubbo of Gentoo with discovering CVE-2017-9869 and identifies American Fuzzy Lop as the fuzzer used. [Primary source](https://blogs.gentoo.org/ago/2017/06/17/lame-global-buffer-overflow-in-ii_step_one-layer2-c/)
