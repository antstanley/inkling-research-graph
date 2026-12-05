---
type: document
title: "Driver Design & Internals - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/DriverInternals.html
description: Findings from the retrieved public document.
source_sha256: 67c8805e22f60d78d6301e8e181e08fd8bd59201b04d819fddb3c5de04457581
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Clang driver aims to ease adoption by letting existing build systems designed for GCC invoke Clang. [Primary source](https://clang.llvm.org/docs/DriverInternals.html)
- The Clang driver stores the original command-line strings in ArgList so each argument can reference its values by index and avoid copying strings. [Primary source](https://clang.llvm.org/docs/DriverInternals.html)

## Extracted text segment 2

- After a successful compilation, the Clang driver warns about arguments that were never accessed. [Primary source](https://clang.llvm.org/docs/DriverInternals.html)
- The Clang driver supports universal builds by creating additional actions that bind the architecture during the Pipeline phase. [Primary source](https://clang.llvm.org/docs/DriverInternals.html)
