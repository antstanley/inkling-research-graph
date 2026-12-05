---
type: document
title: "btrfs(5) — BTRFS documentation"
resource: https://btrfs.readthedocs.io/en/latest/btrfs-man5.html
description: Findings from the retrieved public document.
source_sha256: 3110e36a656b6f2f35c9deec3599566363afeb216c67c1c167216a2b621ad92d
reading_scope: Full extracted publisher body
reviewed_chunks: 9
---

## Extracted text segment 1

- Most BTRFS mount options apply across the filesystem and take effect from the first subvolume mounted. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
- The BTRFS compress-force option attempts compression even when the resulting data may be stored uncompressed to avoid increasing its size. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)

## Extracted text segment 2

- Btrfs implements its v2 free-space cache using a B-tree known as the free space tree. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
- After a crash between sync operations, Btrfs replays pending tree-log operations when it mounts the filesystem. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)

## Extracted text segment 3

- Btrfs balance and scrub skip block groups that contain active swapfile extents, even when those groups also hold extents from other files. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
- Btrfs stores each metadata block’s checksum in its B-tree node header and each data block’s checksum separately in the checksum tree. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)

## Extracted text segment 4

- Btrfs applies transparent compression to individual file extents. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
- Btrfs compression requires both data checksums and copy-on-write. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)

## Extracted text segment 5

- Btrfs exposes separate space accounting for data, metadata, and system block groups. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
- Btrfs can assign a temporary filesystem ID at mount time so devices with the same filesystem ID can be mounted. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)

## Extracted text segment 6

- Btrfs zoned mode stores superblock updates in a ring buffer spanning two consecutive zones to preserve a valid copy during a crash. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
- When unused space reaches a configurable threshold, Btrfs moves the remaining live blocks to a new zone and resets the old zone for reuse. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)

## Extracted text segment 7

- Btrfs RAID56 stripes data and distributes parity across multiple devices, as traditional RAID5 and RAID6 do. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
- A Btrfs balance redistributes filesystem data across devices after a device is added or removed. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)

## Extracted text segment 8

- Btrfs uses copy-on-write to write updated data to a new location and then atomically switch pointers. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
- The Btrfs log tree temporarily records metadata updates until a full transaction commits. Btrfs replays the log after an unclean unmount. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)

## Extracted text segment 9

- Device drivers can accidentally corrupt unrelated memory pages during direct memory access transfers. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
- The source reports that rotational hard drives typically develop failures in individual sectors or small groups of sectors. [Primary source](https://btrfs.readthedocs.io/en/latest/btrfs-man5.html)
