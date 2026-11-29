---
type: document
title: "[Qemu-devel] memory: Add function pointers checks to memory_region_read/"
resource: https://lists.gnu.org/archive/html/qemu-devel/2015-07/msg05421.html
description: Findings from the retrieved public document.
source_sha256: b4e9a6c9a7b3a58181122ab26a92f28b1037be3f302393cdb895bdad3a989aa7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The patch author reports that QEMU can crash when it calls a null function pointer from an uninitialized MemoryRegionOps field. [Primary source](https://lists.gnu.org/archive/html/qemu-devel/2015-07/msg05421.html)
- The proposed patch adds checks in QEMU's shared memory region read and write functions so they call only initialized function pointers. [Primary source](https://lists.gnu.org/archive/html/qemu-devel/2015-07/msg05421.html)
