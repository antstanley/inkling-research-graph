---
type: document
title: "OpenCL Support - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/OpenCLSupport.html
description: Findings from the retrieved public document.
source_sha256: 3a1434f21acb9c96d92cb8f75292cca3dfcd3a491fcc8679b81c434a90d9f29c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Clang attaches metadata to each OpenCL kernel so the runtime can query source-level information about its arguments. [Primary source](https://clang.llvm.org/docs/OpenCLSupport.html)
- OpenCL C 3.0 uses feature-test macros to indicate which optional features are available. [Primary source](https://clang.llvm.org/docs/OpenCLSupport.html)

## Extracted text segment 2

- C++ for OpenCL kernel code can use the C++17 type_traits header when two Clang extensions are enabled for its inclusion. [Primary source](https://clang.llvm.org/docs/OpenCLSupport.html)
- The source reports that type_traits uses the extensions for compile-time checks of type properties, leaving the generated IR and binary free of extension-specific behavior. [Primary source](https://clang.llvm.org/docs/OpenCLSupport.html)
