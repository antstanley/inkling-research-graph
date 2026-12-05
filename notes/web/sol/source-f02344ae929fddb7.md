---
type: document
title: "Byte Ordering"
resource: https://developer.apple.com/library/archive/documentation/CoreFoundation/Conceptual/CFMemoryMgmt/Concepts/ByteOrdering.html
description: Findings from the retrieved public document.
source_sha256: 9bde66c043d812ba6b32eab154ec35c442d1d019beb360d2a72051b9f84f65a7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Intel x86 stores the least significant byte of a two-byte integer at the lowest memory address, using little-endian order. [Primary source](https://developer.apple.com/library/archive/documentation/CoreFoundation/Conceptual/CFMemoryMgmt/Concepts/ByteOrdering.html)
- CFByteOrder.h provides byte-swapping functions for two-byte and four-byte integers and for floating-point values. [Primary source](https://developer.apple.com/library/archive/documentation/CoreFoundation/Conceptual/CFMemoryMgmt/Concepts/ByteOrdering.html)
