---
type: document
title: "Processes, Threads, and Apartments - Win32 apps | Microsoft Learn"
resource: https://learn.microsoft.com/en-us/windows/win32/com/processes--threads--and-apartments?redirectedfrom=MSDN
description: Findings from the retrieved public document.
source_sha256: c9d29208d9032fc09fab04d6d041ee02ca05d5043fca89324179f59b42f7bcd2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Each COM object belongs to one apartment. Threads outside that apartment call the object through a proxy. [Primary source](https://learn.microsoft.com/en-us/windows/win32/com/processes--threads--and-apartments?redirectedfrom=MSDN)
- In a multithreaded apartment, COM objects handle synchronization of calls to their methods. [Primary source](https://learn.microsoft.com/en-us/windows/win32/com/processes--threads--and-apartments?redirectedfrom=MSDN)
