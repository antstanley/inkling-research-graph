---
type: document
title: "archive.openwrt.org"
resource: https://archive.openwrt.org/kamikaze/7.06/release.txt
description: Findings from the retrieved public document.
source_sha256: 0f33c6f56f2bf152e30718d4ec0fa30027d20df0cf859d2407c7dafa2d0b829c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Kamikaze 7.06 replaced NVRAM-based configuration with files stored in the filesystem. [Primary source](https://archive.openwrt.org/kamikaze/7.06/release.txt)
- The firmware ships its files on a read-only squashfs partition and stores changes on a writable jffs2 partition. [Primary source](https://archive.openwrt.org/kamikaze/7.06/release.txt)
