---
type: document
title: "libFuzzer – a library for coverage-guided fuzz testing. - LLVM Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://llvm.org/docs/LibFuzzer.html
description: Findings from the retrieved public document.
source_sha256: 79957df1d53dfd2f9117ba2fc68cd6eaf22ea315aa7beb61a37181823a142e86
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- LibFuzzer uses LLVM’s SanitizerCoverage instrumentation to collect code coverage data. [Primary source](https://llvm.org/docs/LibFuzzer.html)
- The documentation states that LibFuzzer requires a matching Clang version. [Primary source](https://llvm.org/docs/LibFuzzer.html)

## Extracted text segment 2

- LibFuzzer logs event codes and statistics to standard error during a fuzzing run. [Primary source](https://llvm.org/docs/LibFuzzer.html)
- LibFuzzer and AFL use the same corpus layout, with a separate file for each test input. [Primary source](https://llvm.org/docs/LibFuzzer.html)

## Extracted text segment 3

- The documentation recommends running libFuzzer with sanitizers to catch bugs during the test input that triggers them. [Primary source](https://llvm.org/docs/LibFuzzer.html)
- The documentation identifies libraries with small inputs and per-input runtimes under 10 milliseconds as good candidates for libFuzzer when they handle invalid inputs without crashing. [Primary source](https://llvm.org/docs/LibFuzzer.html)
