---
type: document
title: "Control Flow Integrity Design Documentation - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/ControlFlowIntegrityDesign.html
description: Findings from the retrieved public document.
source_sha256: 2e1de8e1c19e6f699ece4190c57aab97fe88946dede3ffcf7f6c8a0814dfaa61
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Clang’s bit-vector scheme marks virtual table address points that are compatible with the static type used at a virtual call site. [Primary source](https://clang.llvm.org/docs/ControlFlowIntegrityDesign.html)
- The interleaved layout places virtual table address points consecutively, allowing the compiler to validate a virtual table pointer with a range check. [Primary source](https://clang.llvm.org/docs/ControlFlowIntegrityDesign.html)

## Extracted text segment 2

- Forward-edge control-flow integrity uses one bit vector per function type to check whether an indirect call targets a function of the expected type. [Primary source](https://clang.llvm.org/docs/ControlFlowIntegrityDesign.html)
- The source reports that cross-DSO control-flow integrity protects calls between instrumented shared libraries and adds overhead beyond monolithic CFI. [Primary source](https://clang.llvm.org/docs/ControlFlowIntegrityDesign.html)

## Extracted text segment 3

- The source proposes a hardware instruction for forward-edge control-flow integrity that checks whether a pointer falls within an allowed range and meets alignment requirements. [Primary source](https://clang.llvm.org/docs/ControlFlowIntegrityDesign.html)
- The source estimates that a compact encoding which traps on a failed check would fit in 8 to 9 bytes. [Primary source](https://clang.llvm.org/docs/ControlFlowIntegrityDesign.html)
