---
type: document
title: "ThreadSanitizer - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/ThreadSanitizer.html
description: Findings from the retrieved public document.
source_sha256: 3e9dd3e53ee53847960767d27d796210f72d0a167bed3e82c3da55a9f8d41799
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- ThreadSanitizer uses compiler instrumentation and a runtime library to detect data races. [Primary source](https://clang.llvm.org/docs/ThreadSanitizer.html)
- ThreadSanitizer's optional Adaptive Delay feature pauses threads at synchronization points to explore more execution orderings and help expose data races. [Primary source](https://clang.llvm.org/docs/ThreadSanitizer.html)

## Extracted text segment 2

- Adaptive delay injection helps expose data races by introducing delays during execution. [Primary source](https://clang.llvm.org/docs/ThreadSanitizer.html)
- By default, adaptive delay samples synchronizing atomic operations more frequently than relaxed atomic operations. [Primary source](https://clang.llvm.org/docs/ThreadSanitizer.html)
