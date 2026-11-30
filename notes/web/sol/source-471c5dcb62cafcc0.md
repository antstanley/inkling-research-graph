---
type: document
title: "Clang-Repl - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/ClangRepl.html
description: Findings from the retrieved public document.
source_sha256: 073e4b515157fae7343ed6d616e0f46b5afc21d68da50e0b10a5416495a337d1
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Clang-Repl compiles C++ input incrementally to LLVM IR and executes it through LLVM’s just-in-time compiler. [Primary source](https://clang.llvm.org/docs/ClangRepl.html)
- When embedded as a library, Clang-Repl can return a captured execution result to the calling program. [Primary source](https://clang.llvm.org/docs/ClangRepl.html)

## Extracted text segment 2

- The C++ REPL uses a dedicated end-of-input token to identify expression statements eligible for automatic value printing when the trailing semicolon is omitted. [Primary source](https://clang.llvm.org/docs/ClangRepl.html)
- Before code generation, Sema marks the top-level statement as missing a semicolon. The AST consumer uses that marker to request a synthesized replacement expression from the interpreter. [Primary source](https://clang.llvm.org/docs/ClangRepl.html)
