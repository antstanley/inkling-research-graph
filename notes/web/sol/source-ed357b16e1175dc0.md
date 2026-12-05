---
type: document
title: "Snapshots, inodes, and filesystem identifiers [LWN.net]"
resource: https://web.archive.org/web/20251228060548/https://lwn.net/Articles/895444/
description: Findings from the retrieved public document.
source_sha256: 9970bbe95f277f6acb5ea65b08e6119f7faea52e91ea0dede0c5578cd4fff7dc
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A Btrfs snapshot preserves the source subvolume's inode numbers as they existed when the snapshot was taken. [Primary source](https://web.archive.org/web/20251228060548/https://lwn.net/Articles/895444/)
- Josef Bacik proposed extending statx() to report the filesystem UUID and a subvolume identifier so network filesystem clients can distinguish files with duplicate inode numbers. [Primary source](https://web.archive.org/web/20251228060548/https://lwn.net/Articles/895444/)

## Extracted text segment 2

- A commenter proposes that applications use file handles in place of inode numbers when file handles are available. NFS already exports those handles. [Primary source](https://web.archive.org/web/20251228060548/https://lwn.net/Articles/895444/)
- The discussion describes Btrfs and ZFS subvolumes as filesystem instances that can span multiple block devices. [Primary source](https://web.archive.org/web/20251228060548/https://lwn.net/Articles/895444/)
