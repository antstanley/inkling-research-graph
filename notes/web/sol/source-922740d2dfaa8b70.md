---
type: document
title: "Constant expressions - cppreference.com"
resource: https://en.cppreference.com/cpp/language/constant_expression
description: Findings from the retrieved public document.
source_sha256: 31f7d792385d10264c54c49907943102e0ccf95057da357ac33e3517ef65e8cd
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- C++ constant expressions can be evaluated at compile time and used as non-type template arguments or array sizes. [Primary source](https://en.cppreference.com/cpp/language/constant_expression)
- C++ permits object creation within a constant expression only for objects of literal types. [Primary source](https://en.cppreference.com/cpp/language/constant_expression)

## Extracted text segment 2

- An integral constant expression has integral or unscoped enumeration type and yields a core constant expression after implicit conversion to a prvalue. [Primary source](https://en.cppreference.com/cpp/language/constant_expression)
- C++20 permits a new expression in a core constant expression when it selects a replaceable global allocation function and the allocated storage is freed during the same evaluation. [Primary source](https://en.cppreference.com/cpp/language/constant_expression)

## Extracted text segment 3

- A variable can be used in a constant expression only if it is constant-initialized, is potentially constant, and its initializing declaration is reachable from the point of use. [Primary source](https://en.cppreference.com/cpp/language/constant_expression)
- C++ classifies expressions in noexcept specifications and static_assert declarations as manifestly constant-evaluated. [Primary source](https://en.cppreference.com/cpp/language/constant_expression)
