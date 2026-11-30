---
type: document
title: "Memory | Android NDK | Android Developers"
resource: https://developer.android.com/ndk/reference/group/memory
description: Findings from the retrieved public document.
source_sha256: e9df736f97feb6fd5b85b48a92fcaa4cbda4bcc4953bc681d1103a5141df0e78
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Android's ASharedMemory_create allocates a shared memory region and returns a file descriptor for it. [Primary source](https://developer.android.com/ndk/reference/group/memory)
- ASharedMemory_setProt removes permissions for future mappings across all processes that hold a descriptor for the region, while preserving permissions on existing mappings. [Primary source](https://developer.android.com/ndk/reference/group/memory)
