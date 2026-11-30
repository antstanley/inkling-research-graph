---
type: document
title: "97191 – Crafted btrfs-image causes access to unallocated memory in btrfs_search_slot(), check_block() and others"
resource: https://bugzilla.kernel.org/show_bug.cgi?id=97191
description: Findings from the retrieved public document.
source_sha256: ad316e5d4674b8ad941cd8004ca7b07f0ea84179479d56833a36fc2a21f0cfa8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The bug report records a segmentation fault after btrfs-progs 3.19.1 read from and wrote to unallocated memory while processing a crafted filesystem image. [Primary source](https://bugzilla.kernel.org/show_bug.cgi?id=97191)
- A maintainer reported that the fix was available in the btrfs-progs development branch. [Primary source](https://bugzilla.kernel.org/show_bug.cgi?id=97191)
