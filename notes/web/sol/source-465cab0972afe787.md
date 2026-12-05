---
type: document
title: "Clang SYCL Linker - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/ClangSYCLLinker.html
description: Findings from the retrieved public document.
source_sha256: e01a1d49ac61b11fd70af0d975c6aca14a05f31e5d53d1c24334510bc1d5a81d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The SYCL linker combines device bitcode with LLVM bitcode libraries and generates SPIR-V from the linked device code. [Primary source](https://clang.llvm.org/docs/ClangSYCLLinker.html)
- By default, the linker repeatedly scans device archives and extracts members that resolve undefined symbols until no more members qualify. [Primary source](https://clang.llvm.org/docs/ClangSYCLLinker.html)
