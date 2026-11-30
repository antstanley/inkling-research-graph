---
type: document
title: "Cross-compilation using Clang - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/CrossCompilation.html
description: Findings from the retrieved public document.
source_sha256: cabc9a077d402951cdb59ed76b32486849774b52ae7eae6fae7641dfff363473
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Clang can use the same compiler binaries for multiple architectures by selecting the target with the -target option. [Primary source](https://clang.llvm.org/docs/CrossCompilation.html)
- A build system that is unaware of cross-compilation can resolve dependencies for the host, causing the build to fail after configuration succeeds. [Primary source](https://clang.llvm.org/docs/CrossCompilation.html)
