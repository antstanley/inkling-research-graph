---
type: document
title: "LLVM IR Generation for EH and Cleanups - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/LLVMExceptionHandlingCodeGen.html
description: Findings from the retrieved public document.
source_sha256: ec9d454da4a407f587a026a6db7fcb498eee7273c974f396fad142efd6df0a81
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Clang records nested cleanup, catch, filter, and termination scopes in EHScopeStack during LLVM IR generation. [Primary source](https://clang.llvm.org/docs/LLVMExceptionHandlingCodeGen.html)
- When several exits share a cleanup block, each stores a destination index that the generated IR uses to select where control flows after cleanup. [Primary source](https://clang.llvm.org/docs/LLVMExceptionHandlingCodeGen.html)
