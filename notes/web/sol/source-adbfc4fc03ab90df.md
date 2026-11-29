---
type: document
title: "NTFS Master File Table (MFT) - NTFS.com"
resource: http://ntfs.com/ntfs-mft.htm
description: Findings from the retrieved public document.
source_sha256: 9e18634747400f38ff9fc5eb32feb416ce94d8741a8258ca3b654dcc6a87e365
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NTFS uses its second master file table record to locate the mirror file if the first record is corrupted. [Primary source](http://ntfs.com/ntfs-mft.htm)
- According to the source, small files and directories, typically 512 bytes or less, can fit entirely within a master file table record. [Primary source](http://ntfs.com/ntfs-mft.htm)
