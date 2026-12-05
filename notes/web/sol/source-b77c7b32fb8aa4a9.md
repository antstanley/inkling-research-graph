---
type: document
title: "ytnef: heap-based buffer overflow in SwapDWord (ytnef.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/05/24/ytnef-heap-based-buffer-overflow-in-swapdword-ytnef-c/
description: Findings from the retrieved public document.
source_sha256: eff791f90dcda755e102fd17996dba87689877f9b2c71e6b5a2c5c331b3dd892
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- ytnef reads TNEF streams stored in winmail.dat files. [Primary source](https://blogs.gentoo.org/ago/2017/05/24/ytnef-heap-based-buffer-overflow-in-swapdword-ytnef-c/)
- The source reports that AddressSanitizer detected a one-byte read immediately past a four-byte heap allocation in SwapDWord in ytnef 1.9.2. [Primary source](https://blogs.gentoo.org/ago/2017/05/24/ytnef-heap-based-buffer-overflow-in-swapdword-ytnef-c/)
