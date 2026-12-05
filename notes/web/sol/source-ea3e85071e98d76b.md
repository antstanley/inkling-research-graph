---
type: document
title: "[Qemu-devel] [PATCH] megasas: Add write function to handle write access"
resource: https://lists.gnu.org/archive/html/qemu-devel/2015-07/msg05188.html
description: Findings from the retrieved public document.
source_sha256: cbac535e857e42896d2c09e83c0baf7712d4d2dc78c5912d1944f51ae0a058b9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The QEMU patch submission attributes a megasas segmentation fault to an uninitialized write callback for PCI BAR 3. [Primary source](https://lists.gnu.org/archive/html/qemu-devel/2015-07/msg05188.html)
- The patch registers a megasas queue write callback that returns immediately without changing device state. [Primary source](https://lists.gnu.org/archive/html/qemu-devel/2015-07/msg05188.html)
