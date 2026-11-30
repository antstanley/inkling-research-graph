---
type: document
title: "src/emdawnwebgpu/CMakeLists.txt - dawn - Git at Google"
resource: https://dawn.googlesource.com/dawn/+/refs/heads/main/src/emdawnwebgpu/CMakeLists.txt
description: Findings from the retrieved public document.
source_sha256: 5d4dc011c9c5a2592f6f2fe4cc65ba0e6aad8025eba6299225e4ba359592c43d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dawn’s CMake build uses an Emscripten helper to generate 32-bit and 64-bit struct metadata for its WebGPU bindings. [Primary source](https://dawn.googlesource.com/dawn/+/refs/heads/main/src/emdawnwebgpu/CMakeLists.txt)
- The build compiles the same WebGPU test sources into two HTML executables, one using Asyncify and the other using JSPI. [Primary source](https://dawn.googlesource.com/dawn/+/refs/heads/main/src/emdawnwebgpu/CMakeLists.txt)
