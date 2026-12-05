---
type: document
title: "Optimize Options (Using the GNU Compiler Collection (GCC))"
resource: https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html
description: Findings from the retrieved public document.
source_sha256: dcfadc85c85753d5894dde1fe422fbd77147c0913e907932e2928dc923f36a26
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- GCC can use information from multiple source files when compiling each one if they are compiled together into a single output file. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- GCC disables most optimization passes at -O0, even when their individual flags are explicitly enabled. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

## Extracted text segment 2

- GCC's -finline-functions option uses heuristics to decide which functions to inline, including functions without an inline declaration. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- GCC's swing modulo scheduling pass reorders instructions in innermost loops so that work from different iterations overlaps. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

## Extracted text segment 3

- GCC's speculative devirtualization uses the type inheritance graph to identify likely targets of virtual calls. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- GCC's -fschedule-insns2 option requests an additional instruction scheduling pass after register allocation. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

## Extracted text segment 4

- GCC’s shrink-wrapping optimization places function prologues immediately before regions that need them. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- GCC’s tail-merging pass combines identical instruction sequences by replacing one sequence with a jump to the other. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

## Extracted text segment 5

- GCC’s unroll-and-jam pass unrolls the outer loop of a nest and fuses the resulting copies of the inner loop. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- GCC’s store-merging pass combines adjacent stores of immediate values narrower than a machine word into fewer, wider stores to reduce the instruction count. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

## Extracted text segment 6

- GCC's predictive commoning optimization reuses computations from earlier loop iterations, especially memory loads and stores. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- GCC can place hot and cold basic blocks in separate sections of assembly and object files to improve paging and cache locality. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

## Extracted text segment 7

- GCC stores GIMPLE in ELF sections of object files and reads it during linking so it can optimize across translation units. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- When the link command omits an optimization level, GCC uses the highest level used to compile the input object files. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

## Extracted text segment 8

- GCC's incremental link-time optimization caches translation-unit output for reuse when recompiling after small code changes. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- GCC's fat LTO objects contain both intermediate language and object code, so they support both link-time optimized and ordinary linking. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

## Extracted text segment 9

- GCC's -fno-signed-zeros option permits floating-point optimizations that treat positive and negative zero as equivalent. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- GCC's -fbranch-probabilities option uses recorded branch execution counts to guide optimization in a subsequent compilation. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)

## Extracted text segment 10

- GCC's section anchors option uses a shared symbol to address nearby objects, which can reduce global offset table entries and accesses on some targets. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
- GCC can clear call-used registers when a function returns to mitigate return-oriented programming attacks or prevent information leakage through registers. [Primary source](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html)
