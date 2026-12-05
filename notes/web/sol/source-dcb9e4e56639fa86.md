---
type: document
title: "Native Hardware Buffer | Android NDK | Android Developers"
resource: https://developer.android.com/ndk/reference/group/a-hardware-buffer
description: Findings from the retrieved public document.
source_sha256: 949fab43f6b3f042fa36be3e88326d18e8e9e071aecfd49fcfd86ca974c62051
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Passing an AHardwareBuffer between processes gives the receiving process a view of the original memory without copying the buffer. [Primary source](https://developer.android.com/ndk/reference/group/a-hardware-buffer)
- Vulkan can access the contents of an AHardwareBuffer as external memory. [Primary source](https://developer.android.com/ndk/reference/group/a-hardware-buffer)

## Extracted text segment 2

- AHardwareBuffer_isSupported checks whether the implementation can allocate a buffer with the requested format and usage flags. [Primary source](https://developer.android.com/ndk/reference/group/a-hardware-buffer)
- AHardwareBuffer_lockPlanes exposes YUV pixel data as three separate planes ordered Y, U, then V. [Primary source](https://developer.android.com/ndk/reference/group/a-hardware-buffer)

## Extracted text segment 3

- AHardwareBuffer_readFromParcel returns a buffer with a reference already acquired. The caller must release that reference with AHardwareBuffer_release. [Primary source](https://developer.android.com/ndk/reference/group/a-hardware-buffer)
- When the fence argument is null, AHardwareBuffer_unlock blocks until all work is complete. [Primary source](https://developer.android.com/ndk/reference/group/a-hardware-buffer)
