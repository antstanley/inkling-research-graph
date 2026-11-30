---
type: document
title: "Value categories - cppreference.com"
resource: https://en.cppreference.com/cpp/language/value_category
description: Findings from the retrieved public document.
source_sha256: 847d192bce59ab28d9be08b6c9b13616cdcf5fd32de77052a7cfb2ee577d2914
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Every C++ expression has a type and belongs to exactly one primary value category: prvalue, xvalue, or lvalue. [Primary source](https://en.cppreference.com/cpp/language/value_category)
- Evaluating a C++ glvalue identifies an object or function. [Primary source](https://en.cppreference.com/cpp/language/value_category)

## Extracted text segment 2

- In C++, both lvalues and xvalues belong to the glvalue category. [Primary source](https://en.cppreference.com/cpp/language/value_category)
- C++17 made copy elision mandatory in some cases, requiring a distinction between prvalue expressions and the temporary objects they initialize. [Primary source](https://en.cppreference.com/cpp/language/value_category)
