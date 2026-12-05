---
type: document
title: "SysadminGuide - btrfs Wiki"
resource: https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html
description: Findings from the retrieved public document.
source_sha256: df579137a0f2afc880582bcef7a9f15cbb5bb5d39fa89ef825b7db3d557d8d51
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Btrfs RAID-1 duplicates data across two chunks allocated on different block devices. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html)
- Each Btrfs subvolume is a POSIX file tree that can be mounted independently. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html)

## Extracted text segment 2

- A Btrfs snapshot is itself a subvolume that initially shares data and metadata with its source through copy-on-write. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html)
- A Btrfs snapshot of a parent subvolume excludes any subvolumes nested within that parent. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html)
