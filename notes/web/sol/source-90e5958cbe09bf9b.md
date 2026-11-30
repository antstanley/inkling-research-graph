---
type: document
title: "User-defined literals (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/language/user_literal
description: Findings from the retrieved public document.
source_sha256: a0bef33b4a581ca8ecde3ec4a885a4a0506c501ce53259163d49494b6adb2831
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- C++ lets integer, floating-point, character, and string literals use custom suffixes to produce objects of user-defined types. [Primary source](https://en.cppreference.com/cpp/language/user_literal)
- The compiler uses unqualified name lookup to resolve the literal operator associated with a user-defined suffix. [Primary source](https://en.cppreference.com/cpp/language/user_literal)

## Extracted text segment 2

- C++ tokenization can absorb a following operator into a user-defined numeric literal, forming an invalid preprocessing token that causes compilation to fail. [Primary source](https://en.cppreference.com/cpp/language/user_literal)
- The C++14 standard library provides chrono duration literals for time units from hours to nanoseconds. [Primary source](https://en.cppreference.com/cpp/language/user_literal)
