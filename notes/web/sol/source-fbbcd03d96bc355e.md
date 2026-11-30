---
type: document
title: "24411 – libFuzzer outputs that crash libc++'s regex engine"
resource: https://bugs.llvm.org/show_bug.cgi?id=24411
description: Findings from the retrieved public document.
source_sha256: f355353567d2d5a75253ab3c5221220c37ac8c0ae79fc3a862ff38d815686d79
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LLVM Bug 24411 was opened to track crashes found by fuzzing the libc++ regular expression engine with Clang’s libFuzzer. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=24411)
- At closure, the maintainer reported that all regex crashes flagged by OSS-Fuzz had been fixed. OSS-Fuzz continued tracking stack overflows, high memory usage, and timeouts. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=24411)
