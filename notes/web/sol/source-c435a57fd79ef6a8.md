---
type: document
title: "src/emdawnwebgpu/InitOnlySample.cpp - dawn - Git at Google"
resource: https://dawn.googlesource.com/dawn/+/refs/heads/main/src/emdawnwebgpu/InitOnlySample.cpp
description: Findings from the retrieved public document.
source_sha256: e1f86335fecce8e7ab3ccc10d04570d7bf6ab4782ed23c0e70ddd8c97b93ac89
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The standalone sample initializes a WebGPU device to test whether dead-code elimination removes the rest of the library. [Primary source](https://dawn.googlesource.com/dawn/+/refs/heads/main/src/emdawnwebgpu/InitOnlySample.cpp)
- The sample waits for the adapter request to finish, then uses that adapter to request a device and waits for the device request to finish. [Primary source](https://dawn.googlesource.com/dawn/+/refs/heads/main/src/emdawnwebgpu/InitOnlySample.cpp)
