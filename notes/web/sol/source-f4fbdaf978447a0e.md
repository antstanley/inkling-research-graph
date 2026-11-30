---
type: document
title: "std::move_constructible - cppreference.com"
resource: https://en.cppreference.com/cpp/concepts/move_constructible
description: Findings from the retrieved public document.
source_sha256: 15830ab749d25cea7f44050dac4471b463a4e814b1fd76b6b961290077414f06
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The C++20 move_constructible concept accepts reference types and object types that support both direct- and copy-initialization from an rvalue of the same type, with the usual semantics. [Primary source](https://en.cppreference.com/cpp/concepts/move_constructible)
- For a non-const object type that models move_constructible, either form of initialization leaves the source rvalue in a valid but unspecified state. [Primary source](https://en.cppreference.com/cpp/concepts/move_constructible)
