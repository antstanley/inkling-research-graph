---
type: document
title: "97171 – Crafted BTRFS-image causes use of unitialized memory in btrfs-progs"
resource: https://bugzilla.kernel.org/show_bug.cgi?id=97171
description: Findings from the retrieved public document.
source_sha256: dd9abc6d606999a1bf31ef2070c35c8c8fa4d1297427c844aef80995b032a057
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The bug reporter reproduced a btrfs-progs 3.19.1 crash on both x86-64 and i686 while checking a crafted Btrfs image. [Primary source](https://bugzilla.kernel.org/show_bug.cgi?id=97171)
- The report's Valgrind trace recorded a one-byte invalid read during a memory copy in the filesystem check. [Primary source](https://bugzilla.kernel.org/show_bug.cgi?id=97171)
