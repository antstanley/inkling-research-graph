---
type: document
title: "svn.netlabs.org"
resource: https://svn.netlabs.org/repos/fat32/branches/fat32-0.9/src/fat32.txt
description: Findings from the retrieved public document.
source_sha256: 52d6940bd7d204cad8246bb42d08f04abe34b84f5537ee4cba461f6fc86f7daa
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- PARTFILT.FLT enables OS/2 to recognize FAT32 partitions. [Primary source](https://svn.netlabs.org/repos/fat32/branches/fat32-0.9/src/fat32.txt)
- The documentation specifies that this FAT32.IFS version supports only disks with 512-byte sectors. [Primary source](https://svn.netlabs.org/repos/fat32/branches/fat32-0.9/src/fat32.txt)

## Extracted text segment 2

- FAT32.IFS tracks free space internally and writes the updated amount to disk at shutdown. [Primary source](https://svn.netlabs.org/repos/fat32/branches/fat32-0.9/src/fat32.txt)
- FAT32.IFS stores a file or directory's extended attributes in a companion file with hidden, read-only and system attributes. [Primary source](https://svn.netlabs.org/repos/fat32/branches/fat32-0.9/src/fat32.txt)

## Extracted text segment 3

- FAT32.IFS 0.70 introduced extended attributes, enabled by specifying /EAS after FAT32.IFS in config.sys. [Primary source](https://svn.netlabs.org/repos/fat32/branches/fat32-0.9/src/fat32.txt)
- The version 0.84 notes report that FAT32.IFS sped up large-file access by tracking each open file's first and last clusters and each open instance's current cluster. [Primary source](https://svn.netlabs.org/repos/fat32/branches/fat32-0.9/src/fat32.txt)

## Extracted text segment 4

- Version 0.89 changed FAT32.IFS to flush its internal buffers when shutdown begins. [Primary source](https://svn.netlabs.org/repos/fat32/branches/fat32-0.9/src/fat32.txt)
- Version 0.90 copied cached data to a separate memory area before writing it to disk, freeing cache sectors for reuse sooner. [Primary source](https://svn.netlabs.org/repos/fat32/branches/fat32-0.9/src/fat32.txt)
