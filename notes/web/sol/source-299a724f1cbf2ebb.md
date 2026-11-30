---
type: document
title: "ytnef: heap-based buffer overflow in DecompressRTF (ytnef.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/05/24/ytnef-heap-based-buffer-overflow-in-decompressrtf-ytnef-c/
description: Findings from the retrieved public document.
source_sha256: d31aa4af1b8b808fe5e813b8e2fe9982107597c7a9ea4ef02c69cc5a6b9445bc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- ytnef reads TNEF streams stored in winmail.dat files. [Primary source](https://blogs.gentoo.org/ago/2017/05/24/ytnef-heap-based-buffer-overflow-in-decompressrtf-ytnef-c/)
- The advisory reports that AddressSanitizer detected a one-byte read just past a 798-byte heap allocation in DecompressRTF. [Primary source](https://blogs.gentoo.org/ago/2017/05/24/ytnef-heap-based-buffer-overflow-in-decompressrtf-ytnef-c/)
