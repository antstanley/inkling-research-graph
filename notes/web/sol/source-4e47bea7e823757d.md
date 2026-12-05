---
type: document
title: "ytnef: heap-based-buffer overflow in SwapWord (ytnef.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/05/24/ytnef-heap-based-buffer-overflow-in-swapword-ytnef-c/
description: Findings from the retrieved public document.
source_sha256: 50ab28bb95c831a74dc299e8c57386e1e650a691221443ce86b962b00bf0cf30
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- ytnef reads TNEF streams from winmail.dat files. [Primary source](https://blogs.gentoo.org/ago/2017/05/24/ytnef-heap-based-buffer-overflow-in-swapword-ytnef-c/)
- The advisory reports that AddressSanitizer detected a one-byte read immediately past an eight-byte heap allocation in ytnef's SwapWord function. [Primary source](https://blogs.gentoo.org/ago/2017/05/24/ytnef-heap-based-buffer-overflow-in-swapword-ytnef-c/)
