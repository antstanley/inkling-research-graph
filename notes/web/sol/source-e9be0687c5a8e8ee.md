---
type: document
title: "23057 – fuzz clang"
resource: https://bugs.llvm.org/show_bug.cgi?id=23057
description: Findings from the retrieved public document.
source_sha256: 41060bc9875f3c2d095169c06b627e8b27e0aa05dd04944a5af4566168d54f49
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- LLVM Bug 23057 was proposed as a central tracker for Clang fuzzing activity. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)
- The bug report says an automated build bot ran the Clang fuzzer around the clock. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)

## Extracted text segment 2

- Sami Liedes reported that adding test cases raised the number of distinct Clang crashes from 68 to 88. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)
- Sean Silva argued that Clang memory leaks on invalid input could destabilize long-running applications that embed Clang, including IDEs. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)

## Extracted text segment 3

- The report says the Clang and clang-format fuzzing bot was extended to test builds with assertions enabled and disabled. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)
- The report records two AddressSanitizer detections of 20-byte reads from freed heap memory during Clang token lexing. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)

## Extracted text segment 4

- The source reports that AddressSanitizer detected a 20-byte read from freed heap memory during Clang token lexing. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)
- The source reports that AddressSanitizer detected a heap-buffer overflow while Clang's lexer searched for the end of a conflict marker. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)

## Extracted text segment 5

- The Clang diagnostic says that the pragma operator requires a parenthesized string literal. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)
- The bug report records a Clang 4.0 assertion failure and shows the preprocessor's PeekAhead function in the stack trace. [Primary source](https://bugs.llvm.org/show_bug.cgi?id=23057)
