---
type: document
title: "97271 – Crafted BTRFS-image causes invalid memory access in userland tool"
resource: https://bugzilla.kernel.org/show_bug.cgi?id=97271
description: Findings from the retrieved public document.
source_sha256: 8253df771c7b8d2c81471508cc15b9ce5f072426672dad0b9060946ed4325056
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The bug report says a crafted Btrfs image caused btrfs check v3.19.1 to write outside allocated memory and crash. [Primary source](https://bugzilla.kernel.org/show_bug.cgi?id=97271)
- David Sterba reported that the fix shipped in btrfs-progs 4.2.1. [Primary source](https://bugzilla.kernel.org/show_bug.cgi?id=97271)
