---
type: document
title: "Source-based Code Coverage - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/SourceBasedCodeCoverage.html
description: Findings from the retrieved public document.
source_sha256: f9dd7ae2424767db08a6626b11d13f66d3c6ce8afd97c0d369d6aae0d7b2e1b2
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Clang’s source-based coverage uses the abstract syntax tree and preprocessor information directly. [Primary source](https://clang.llvm.org/docs/SourceBasedCodeCoverage.html)
- The llvm-profdata merge tool can combine multiple raw profiles and index them in the same operation. [Primary source](https://clang.llvm.org/docs/SourceBasedCodeCoverage.html)

## Extracted text segment 2

- LLVM creates a fixed mapping from source regions to profile counters before optimization. [Primary source](https://clang.llvm.org/docs/SourceBasedCodeCoverage.html)
- The LLVM profiling runtime can write profile data to a caller-provided memory buffer in freestanding environments that lack a filesystem. [Primary source](https://clang.llvm.org/docs/SourceBasedCodeCoverage.html)
