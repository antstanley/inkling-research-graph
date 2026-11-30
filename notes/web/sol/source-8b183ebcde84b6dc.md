---
type: document
title: "lame: heap-based buffer overflow in fill_buffer_resample (util.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/06/17/lame-heap-based-buffer-overflow-in-fill_buffer_resample-util-c/
description: Findings from the retrieved public document.
source_sha256: 2486a2849166fe8985088b27d59cad4b0f448e9fc3d7126f8b3a0e197c44578c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LAME encodes MPEG Audio Layer III audio and is licensed under the LGPL. [Primary source](https://blogs.gentoo.org/ago/2017/06/17/lame-heap-based-buffer-overflow-in-fill_buffer_resample-util-c/)
- The post reports that AddressSanitizer detected a four-byte read starting four bytes before a 128-byte heap allocation in LAME's fill_buffer_resample function. [Primary source](https://blogs.gentoo.org/ago/2017/06/17/lame-heap-based-buffer-overflow-in-fill_buffer_resample-util-c/)
