---
type: document
title: "Order of evaluation - cppreference.com"
resource: https://en.cppreference.com/cpp/language/eval_order
description: Findings from the retrieved public document.
source_sha256: 1ae0aabba5bf3d8387b24b2ff7cf1ca60bc5ad899969f236e230e02d3d2e232d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The order of evaluation of C++ function arguments is generally unspecified. [Primary source](https://en.cppreference.com/cpp/language/eval_order)
- Within a thread, an evaluation sequenced before another finishes before the second begins. [Primary source](https://en.cppreference.com/cpp/language/eval_order)

## Extracted text segment 2

- In pre-C++11 sequencing rules, a sequence point occurs after all function arguments have been evaluated and before the function body begins executing. [Primary source](https://en.cppreference.com/cpp/language/eval_order)
- The source reports that defect report CWG 1949 retroactively defined “sequenced after” as the inverse of “sequenced before” for C++11. [Primary source](https://en.cppreference.com/cpp/language/eval_order)
