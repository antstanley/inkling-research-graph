---
type: document
title: "Advanced format (4K) disk compatibility update - Win32 apps | Microsoft Learn"
resource: https://learn.microsoft.com/en-us/windows/win32/w8cookbook/advanced-format--4k--disk-compatibility-update?redirectedfrom=MSDN
description: Findings from the retrieved public document.
source_sha256: 33ae70c269c54997282eb65193172fa6aba15c4e7c46923555129ac3570c58da
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The article explains how Windows applications can improve compatibility with Advanced Format disks. [Primary source](https://learn.microsoft.com/en-us/windows/win32/w8cookbook/advanced-format--4k--disk-compatibility-update?redirectedfrom=MSDN)
- The article explains that an interrupted read-modify-write on a 512e disk can corrupt a physical sector and destroy all eight logical sectors it contains. [Primary source](https://learn.microsoft.com/en-us/windows/win32/w8cookbook/advanced-format--4k--disk-compatibility-update?redirectedfrom=MSDN)

## Extracted text segment 2

- The source explains that padding each commit record to the physical sector size on a 512e disk helps limit data loss to one record if a sector fails. [Primary source](https://learn.microsoft.com/en-us/windows/win32/w8cookbook/advanced-format--4k--disk-compatibility-update?redirectedfrom=MSDN)
- The Windows 8 sector size query supports file handles on remote volumes over SMB2. [Primary source](https://learn.microsoft.com/en-us/windows/win32/w8cookbook/advanced-format--4k--disk-compatibility-update?redirectedfrom=MSDN)
