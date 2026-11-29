---
type: document
title: "Guid.ToByteArray Method (System) | Microsoft Learn"
resource: https://learn.microsoft.com/en-us/dotnet/api/system.guid.tobytearray?view=net-9.0
description: Findings from the retrieved public document.
source_sha256: 6076a0d3120863a9a82d813e32ac362b184429888b5b0a8b215c25d87c401a5d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Boolean overload of Guid.ToByteArray uses big-endian byte order when passed true and little-endian byte order when passed false. [Primary source](https://learn.microsoft.com/en-us/dotnet/api/system.guid.tobytearray?view=net-9.0)
- Microsoft’s example shows that constructing a Guid from the bytes returned by the parameterless ToByteArray method reproduces the original value. [Primary source](https://learn.microsoft.com/en-us/dotnet/api/system.guid.tobytearray?view=net-9.0)
