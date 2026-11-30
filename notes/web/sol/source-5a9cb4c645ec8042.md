---
type: document
title: "Debugging C++ Coroutines - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/DebuggingCoroutines.html
description: Findings from the retrieved public document.
source_sha256: 0a75a40a30594143495b40db523282953b890a265975444865f22d616aa03573
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The guide covers debugging C++ coroutines with Clang and LLDB, including generators and asynchronous tasks. [Primary source](https://clang.llvm.org/docs/DebuggingCoroutines.html)
- A C++ coroutine generator resumes when the caller requests a value and suspends again when it yields that value. [Primary source](https://clang.llvm.org/docs/DebuggingCoroutines.html)

## Extracted text segment 2

- In the source’s C++ example, the debugger reconstructs the coroutine call chain by following continuation pointers stored in successive coroutine promises. [Primary source](https://clang.llvm.org/docs/DebuggingCoroutines.html)
- LLVM’s CoroSplit pass moves local variables that remain live across suspension points into the coroutine frame. [Primary source](https://clang.llvm.org/docs/DebuggingCoroutines.html)

## Extracted text segment 3

- Clang 21.0 and later emit labels that GDB can use to map coroutine suspension points to source lines. [Primary source](https://clang.llvm.org/docs/DebuggingCoroutines.html)
- The LLDB script can display a backtrace that interleaves asynchronous coroutine frames with regular stack frames. [Primary source](https://clang.llvm.org/docs/DebuggingCoroutines.html)

## Extracted text segment 4

- The GDB pretty-printer supports C++ coroutine handles from both libc++ and libstdc++. [Primary source](https://clang.llvm.org/docs/DebuggingCoroutines.html)
- The GDB frame filter follows coroutine continuations to add asynchronous frames to the backtrace. [Primary source](https://clang.llvm.org/docs/DebuggingCoroutines.html)
