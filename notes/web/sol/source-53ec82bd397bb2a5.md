---
type: document
title: "“Clang” CFE Internals Manual - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/InternalsManual.html
description: Findings from the retrieved public document.
source_sha256: b54eed63f30ff81017e900a06e9216a143b951a33b1d21d4449028f5b54ac2e0
reading_scope: Full extracted publisher body
reviewed_chunks: 13
---

## Extracted text segment 1

- The document explains key APIs and design decisions in the Clang C front end for developers working on Clang. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang diagnostic format strings use markers to control where arguments appear and how they are displayed. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 2

- Clang’s plural formatter uses the first form whose condition evaluates to true. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang’s fix-it hints describe source edits that can be represented as insertions, removals, or replacements. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 3

- Clang stores precompiled headers by serializing its internal data structures in the LLVM bitstream format. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang uses declarative TableGen annotations to automate parsing frontend command-line arguments into CompilerInvocation and generating arguments from it. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 4

- The preprocessor reads tokens from either a buffer lexer or a buffered token stream. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- The parser replaces existing tokens with annotation tokens to record semantic information it has determined. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 5

- Clang's recursive-descent parser pulls tokens from the preprocessor and reports parsing progress to Sema. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang's AST preserves source-level constructs so refactoring tools can recover how the program was written. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 6

- Clang's source-centric declaration view preserves all redeclarations in their original source order. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang's declaration lookup uses an array built on demand for small contexts and a hash table for contexts with more declarations. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 7

- Clang continues parsing with an AST after encountering errors so it can detect additional errors in the same input. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang’s Recovery AST uses placeholder nodes to retain source locations, child nodes, and the approximate structure of malformed code. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 8

- The AST importer tracks dependency cycles so it can mark affected declarations as erroneous even after they leave the active import path. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang’s control-flow graph represents source-level control flow for one statement, including a function body or a simple expression. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 9

- Clang’s control-flow graph uses edges between basic blocks to represent conditional control flow. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang’s documented constant-folding design uses a single recursive evaluator to classify scalar expressions and track whether foldable expressions have side effects. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 10

- The Clang documentation explains how to add a custom compiler attribute. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang processes attributes in three stages. It parses the attribute, converts it to a semantic representation, and then applies semantic handling. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 11

- Clang can parse target-specific attributes with the same spelling as a single attribute kind while generating distinct semantic classes for each target. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang’s template instantiation transforms an expression’s subexpressions and types before rebuilding the expression through semantic analysis. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 12

- Clang's testing guidance calls for tests that demonstrate the behavior change for every functional change. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang's -verify option reads directives in test file comments to check whether expected diagnostics appear at the specified source locations. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)

## Extracted text segment 13

- Clang groups most C++ defect report tests into large files to reduce process startup overhead during test runs. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
- Clang can define a feature test macro on a per-target basis when support varies across targets. [Primary source](https://clang.llvm.org/docs/InternalsManual.html)
