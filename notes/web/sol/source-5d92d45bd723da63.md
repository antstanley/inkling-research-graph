---
type: document
title: "C++ Type Aware Allocators - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/CXXTypeAwareAllocators.html
description: Findings from the retrieved public document.
source_sha256: 3d34c14400c7282d484bba8641dc1a7626dda2a306037e6458ec5253827268b0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Clang implements P2719, which passes a type-identity tag as the first argument to type-aware allocation and deallocation operators. [Primary source](https://clang.llvm.org/docs/CXXTypeAwareAllocators.html)
- Type-aware allocators always receive implicit alignment and size arguments. Any explicit placement arguments follow them. [Primary source](https://clang.llvm.org/docs/CXXTypeAwareAllocators.html)
