---
type: document
title: "Structured binding declaration (since C++17) - cppreference.com"
resource: https://en.cppreference.com/cpp/language/structured_binding
description: Findings from the retrieved public document.
source_sha256: 74168213ddcd49f6ab61ddfa82052ac3e520c1c74e61f91f2ccf085eb70fedfc
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A C++ structured binding declaration introduces names in the surrounding scope that refer to subobjects or elements of the object denoted by the initializer expression. [Primary source](https://en.cppreference.com/cpp/language/structured_binding)
- For an array of known bound, each structured binding names an lvalue referring to the corresponding array element. [Primary source](https://en.cppreference.com/cpp/language/structured_binding)

## Extracted text segment 2

- For tuple-like structured bindings, decltype applied to a binding name yields the corresponding element type supplied by std::tuple_element. [Primary source](https://en.cppreference.com/cpp/language/structured_binding)
- C++26 allows a structured binding of size zero when its sole identifier introduces an empty pack. [Primary source](https://en.cppreference.com/cpp/language/structured_binding)
