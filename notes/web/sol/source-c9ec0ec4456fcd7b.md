---
type: document
title: "Btrfs: add support for inode properties - kernel/git/torvalds/linux.git - Linux kernel source tree"
resource: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=63541927c8d11d2686778b1e8ec71c14b4fd53e4
description: Findings from the retrieved public document.
source_sha256: d7e24a34758e8b5e5ba068f448668797254f84b46e66416a358f2363396097c4
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Btrfs change adds generic inode properties stored as extended attributes. Inheritable directory properties apply to newly created inodes and take precedence over subvolume properties. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=63541927c8d11d2686778b1e8ec71c14b4fd53e4)
- Across five runs, the commit reports that creating one million files took an average of 518.51 seconds with mount-level LZO compression and 537.72 seconds with one inherited LZO compression property. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=63541927c8d11d2686778b1e8ec71c14b4fd53e4)

## Extracted text segment 2

- The Btrfs compression property selects LZO or zlib and stores that choice in the inode’s force_compress field. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=63541927c8d11d2686778b1e8ec71c14b4fd53e4)
- Btrfs subvolume property inheritance copies eligible properties from the parent subvolume’s root inode to the child subvolume’s root inode. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=63541927c8d11d2686778b1e8ec71c14b4fd53e4)

## Extracted text segment 3

- The patch defines the btrfs. extended attribute prefix and adds it to the Btrfs name validator. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=63541927c8d11d2686778b1e8ec71c14b4fd53e4)
- The patch routes removal of btrfs. extended attributes through the Btrfs property setter with a null value, zero size, and the replace flag. [Primary source](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit?id=63541927c8d11d2686778b1e8ec71c14b4fd53e4)
