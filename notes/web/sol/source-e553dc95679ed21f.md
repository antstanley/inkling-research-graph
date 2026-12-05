---
type: document
title: "HIP Support - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/HIPSupport.html
description: Findings from the retrieved public document.
source_sha256: 7c19360e4c7ae08caac7fa4760d42dc2e7055d29dbad0e4bcc940963a65eaf1f
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- HIP lets developers use a single codebase to offload computation to different hardware platforms. [Primary source](https://clang.llvm.org/docs/HIPSupport.html)
- Clang provides partial HIP support for Intel GPUs through CHIP-Star, which implements the HIP runtime on top of oneAPI Level Zero or OpenCL. [Primary source](https://clang.llvm.org/docs/HIPSupport.html)

## Extracted text segment 2

- Clang's HIP mode with relocatable device code supports function pointers defined in one translation unit and used in another. [Primary source](https://clang.llvm.org/docs/HIPSupport.html)
- Clang supports C++17 class template argument deduction in HIP host and device code, allowing constructor arguments to determine omitted template arguments. [Primary source](https://clang.llvm.org/docs/HIPSupport.html)

## Extracted text segment 3

- Clang implicitly includes a forwarding header that routes offloaded C++ standard algorithm calls to an accelerator-specific library. [Primary source](https://clang.llvm.org/docs/HIPSupport.html)
- The documentation lists C++ Standard Parallelism Offload support for AMD GPUs on Linux with ROCm. [Primary source](https://clang.llvm.org/docs/HIPSupport.html)

## Extracted text segment 4

- On AMDGPU, device profile-guided optimization records whether all lanes in a wave are usually active when they enter an instrumented block. [Primary source](https://clang.llvm.org/docs/HIPSupport.html)
- Clang supports source-based coverage for HIP device code on AMD GPUs and writes the device coverage counters to a .profraw file at process exit. [Primary source](https://clang.llvm.org/docs/HIPSupport.html)
