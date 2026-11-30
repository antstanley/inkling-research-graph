---
type: document
title: "SafeStack - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/SafeStack.html
description: Findings from the retrieved public document.
source_sha256: 2a0697c7d21bffeea3ca633e1f9494a068e1abc7fd2a0b2fd25697d8bc9e057f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- SafeStack separates the program stack into two regions to protect return addresses, register spills, and safely accessed local variables from buffer overflows on the unsafe stack. [Primary source](https://clang.llvm.org/docs/SafeStack.html)
- The source reports that SafeStack instrumentation adds less than 0.1% overhead on average across a range of benchmarks. [Primary source](https://clang.llvm.org/docs/SafeStack.html)
