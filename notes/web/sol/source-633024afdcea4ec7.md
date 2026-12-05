---
type: document
title: "Order of evaluation - cppreference.com"
resource: https://cppreference.com/cpp/language/eval_order
description: Findings from the retrieved public document.
source_sha256: 1ae0aabba5bf3d8387b24b2ff7cf1ca60bc5ad899969f236e230e02d3d2e232d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- C++ generally leaves operand evaluation order unspecified, so the compiler may choose a different order each time it evaluates the same expression. [Primary source](https://cppreference.com/cpp/language/eval_order)
- In C++, each full-expression is sequenced before the next full-expression. [Primary source](https://cppreference.com/cpp/language/eval_order)

## Extracted text segment 2

- In pre-C++11 C++, a sequence point occurs after all function arguments are evaluated and before the function body starts executing. [Primary source](https://cppreference.com/cpp/language/eval_order)
- In pre-C++11 C++, modifying the same object more than once between consecutive sequence points during expression evaluation causes undefined behavior. [Primary source](https://cppreference.com/cpp/language/eval_order)
