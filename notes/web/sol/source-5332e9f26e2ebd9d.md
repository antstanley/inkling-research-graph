---
type: document
title: "lame: global-buffer-overflow in III_i_stereo (layer3.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/06/17/lame-global-buffer-overflow-in-iii_i_stereo-layer3-c/
description: Findings from the retrieved public document.
source_sha256: ae01d748b18a11f6c53d8966134552479c0a77cfb9d2d7c682851b00da0548fc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The post reports that AddressSanitizer detected a four-byte out-of-bounds read in LAME's III_i_stereo function. [Primary source](https://blogs.gentoo.org/ago/2017/06/17/lame-global-buffer-overflow-in-iii_i_stereo-layer3-c/)
- The post credits American Fuzzy Lop with finding the LAME bug. [Primary source](https://blogs.gentoo.org/ago/2017/06/17/lame-global-buffer-overflow-in-iii_i_stereo-layer3-c/)
