---
type: document
title: "Implicit conversions - cppreference.com"
resource: https://en.cppreference.com/cpp/language/implicit_conversion
description: Findings from the retrieved public document.
source_sha256: 9fa4d20e0f48f862ae1afa5bb59ae2213660a0f021718fa843f94b74976a10fe
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- A C++ implicit conversion sequence can include one user-defined conversion, with an optional standard conversion sequence on either side. [Primary source](https://en.cppreference.com/cpp/language/implicit_conversion)
- C++ can implicitly convert a function lvalue to a prvalue pointer to the same function. [Primary source](https://en.cppreference.com/cpp/language/implicit_conversion)

## Extracted text segment 2

- Temporary materialization initializes a temporary object from a prvalue and yields an xvalue that denotes the object. [Primary source](https://en.cppreference.com/cpp/language/implicit_conversion)
- Integral promotions preserve the original value when converting to the destination integer type. [Primary source](https://en.cppreference.com/cpp/language/implicit_conversion)

## Extracted text segment 3

- A pointer prvalue to a non-throwing function can convert to a pointer prvalue to a potentially throwing function. [Primary source](https://en.cppreference.com/cpp/language/implicit_conversion)
- Before C++11, a user-defined conversion to bool could be followed by a standard conversion to int, allowing unintended integer operations on class objects. [Primary source](https://en.cppreference.com/cpp/language/implicit_conversion)
