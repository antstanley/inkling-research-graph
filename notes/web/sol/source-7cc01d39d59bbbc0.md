---
type: document
title: "ShadowCallStack - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/ShadowCallStack.html
description: Findings from the retrieved public document.
source_sha256: 7b76e5886f45481c93a6cd504ae0758bb22aa417febed27e4402b7e40fbbbd64
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- ShadowCallStack protects return addresses from overwrites by saving and restoring them on a separate stack in non-leaf functions. [Primary source](https://clang.llvm.org/docs/ShadowCallStack.html)
- The shadow call stack holds only return addresses to reduce memory use and improve cache locality. [Primary source](https://clang.llvm.org/docs/ShadowCallStack.html)
