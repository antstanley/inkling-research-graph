---
type: document
title: "Ext4 Metadata Checksums - Ext4"
resource: https://archive.kernel.org/oldwiki/ext4.wiki.kernel.org/index.php/Ext4_Metadata_Checksums.html
description: Findings from the retrieved public document.
source_sha256: dba31cabba9b5b67e402f8c235e08164473479d47f24495e5f83bf11c4e749db
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The ext4 metadata checksum retrofit uses CRC32C to detect accidental corruption while minimizing changes to the on-disk layout. [Primary source](https://archive.kernel.org/oldwiki/ext4.wiki.kernel.org/index.php/Ext4_Metadata_Checksums.html)
- The source reports that 29 of 250,000 directories examined contained blocks with insufficient space for the 12-byte checksum tail. [Primary source](https://archive.kernel.org/oldwiki/ext4.wiki.kernel.org/index.php/Ext4_Metadata_Checksums.html)

## Extracted text segment 2

- The ext4 htree design lowers the entry limit by one to make room for a CRC32C checksum at the end of each root or internal node block. [Primary source](https://archive.kernel.org/oldwiki/ext4.wiki.kernel.org/index.php/Ext4_Metadata_Checksums.html)
- The ext4 proposal extends the inode checksum to cover the extra space after the inode structure, where extended attributes can be stored. [Primary source](https://archive.kernel.org/oldwiki/ext4.wiki.kernel.org/index.php/Ext4_Metadata_Checksums.html)
