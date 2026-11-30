---
type: document
title: "Thread Safety Analysis - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/ThreadSafetyAnalysis.html
description: Findings from the retrieved public document.
source_sha256: ac6fcd916ee9532c67c74969de181e09186205fd327f960666cde6bbeaa9c29f
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Clang Thread Safety Analysis warns about potential race conditions in C++ code at compile time. [Primary source](https://clang.llvm.org/docs/ThreadSafetyAnalysis.html)
- For guarded data, the analysis requires shared or exclusive access for reads and exclusive access for writes. [Primary source](https://clang.llvm.org/docs/ThreadSafetyAnalysis.html)

## Extracted text segment 2

- ACQUIRED_BEFORE and ACQUIRED_AFTER specify the order in which mutexes must be acquired to prevent deadlock. [Primary source](https://clang.llvm.org/docs/ThreadSafetyAnalysis.html)
- Thread safety analysis uses a function’s declared attributes to check calls without inlining their bodies. [Primary source](https://clang.llvm.org/docs/ThreadSafetyAnalysis.html)

## Extracted text segment 3

- Thread safety analysis supports any threading library whose API is wrapped in appropriately annotated classes and methods. [Primary source](https://clang.llvm.org/docs/ThreadSafetyAnalysis.html)
- The example MutexLocker releases its associated mutex when the locker is destroyed if it still holds the lock. [Primary source](https://clang.llvm.org/docs/ThreadSafetyAnalysis.html)
