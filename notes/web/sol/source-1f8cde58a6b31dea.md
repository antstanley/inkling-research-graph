---
type: document
title: "FAQ - btrfs Wiki"
resource: https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html
description: Findings from the retrieved public document.
source_sha256: 961d9b6b9913f1013bf33ea9ee27d75b141f77ec71d97a7ef8d17f5e14b925cc
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The archived Btrfs wiki explains that a filesystem can report free space while writes fail because all device space has been allocated and the metadata allocation is nearly full. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)
- The archived Btrfs wiki states that version 0.16 writes data extents to disk before updating metadata to keep file data consistent with stored checksums after a crash. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)

## Extracted text segment 2

- Btrfs copy-on-write operations build a new metadata tree with updated data references and checksums, then atomically switch the superblock to that tree. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)
- The source describes two ways to discard unused blocks in Btrfs: automatically as space is freed and on demand with fstrim. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)

## Extracted text segment 3

- Btrfs pools storage across all devices in the filesystem and allocates space from that pool as needed. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)
- Btrfs RAID-1 stores two copies of each byte, so a data allocation consumes twice its logical size in raw disk space. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)

## Extracted text segment 4

- Btrfs snapshots initially share data blocks with their source subvolume, so damage to a shared block can affect both. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)
- The source says Btrfs sizes its global block reserve dynamically based on filesystem size, up to a maximum of 512 MiB. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)

## Extracted text segment 5

- Btrfs allows generic mount options to vary by subvolume. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)
- The source explains that Btrfs RAID 5 and RAID 6 can rebuild only the blocks in use when a device is replaced or re-added. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/FAQ.html)
