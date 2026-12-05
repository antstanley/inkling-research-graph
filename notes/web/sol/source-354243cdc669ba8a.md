---
type: document
title: "HardwareBuffer | API reference | Android Developers"
resource: https://developer.android.com/reference/android/hardware/HardwareBuffer
description: Findings from the retrieved public document.
source_sha256: 3985f2f5c8e0955842f988be33440e05e94b662055983a204326cd3618634c42
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Android's HardwareBuffer wraps a native AHardwareBuffer and lets separate application processes share a memory buffer. [Primary source](https://developer.android.com/reference/android/hardware/HardwareBuffer)
- HardwareBuffer.isSupported checks whether the system supports a buffer with the specified dimensions, format, layer count, and usage flags. [Primary source](https://developer.android.com/reference/android/hardware/HardwareBuffer)

## Extracted text segment 2

- With front-buffer rendering and USAGE_COMPOSER_OVERLAY, Android tries to assign the buffer an overlay plane and avoid caching it in intermediate composition buffers. [Primary source](https://developer.android.com/reference/android/hardware/HardwareBuffer)
- Android's P210 format uses a semiplanar 4:2:2 YCbCr layout with a full-size luma plane followed by an interleaved chroma plane of the same dimensions. [Primary source](https://developer.android.com/reference/android/hardware/HardwareBuffer)
