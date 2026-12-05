---
type: document
title: "Value categories - cppreference.com"
resource: https://cppreference.com/cpp/language/value_category
description: Findings from the retrieved public document.
source_sha256: 847d192bce59ab28d9be08b6c9b13616cdcf5fd32de77052a7cfb2ee577d2914
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Every C++ expression has a type and exactly one primary value category, which can be prvalue, xvalue, or lvalue. [Primary source](https://cppreference.com/cpp/language/value_category)
- Evaluating a glvalue determines the identity of an object or function. [Primary source](https://cppreference.com/cpp/language/value_category)

## Extracted text segment 2

- C++11 redefined expression value categories around two independent properties: whether an expression has identity and whether it can be moved from. [Primary source](https://cppreference.com/cpp/language/value_category)
- C++17 made copy elision mandatory in some cases, separating prvalue expressions from the temporary objects they initialize. [Primary source](https://cppreference.com/cpp/language/value_category)
