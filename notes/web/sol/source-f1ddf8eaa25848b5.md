---
type: document
title: "x86/efi: Add early thunk code to go from 64-bit to 32-bit - kernel/git/torvalds/linux.git - Linux kernel source tree"
resource: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=0154416a71c2a84c3746c8dd8ed25287e36934d3
description: Findings from the retrieved public document.
source_sha256: e7aebe9498a36517a13b8dadb502c9c18b64d336f55f4b88c09082042bb43b40
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The x86 EFI boot stub switches from IA32e mode to protected mode so a 64-bit Linux kernel can call 32-bit EFI services. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=0154416a71c2a84c3746c8dd8ed25287e36934d3)
- The EFI boot stub reloads the firmware's global descriptor table to accommodate firmware timer events that may still be running. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=0154416a71c2a84c3746c8dd8ed25287e36934d3)
