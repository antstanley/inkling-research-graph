---
type: document
title: "Constant initialization - cppreference.com"
resource: https://en.cppreference.com/cpp/language/constant_initialization
description: Findings from the retrieved public document.
source_sha256: 7b16733bf6af285743be8f5e2b5db81550dfd7c7990f06c7fab083d788c93111
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- C++ guarantees that constant initialization finishes before any other initialization of a static or thread-local object begins. [Primary source](https://en.cppreference.com/cpp/language/constant_initialization)
- A compiler may use constant initialization for other static or thread-local objects if it can guarantee the same value as under the standard initialization order. [Primary source](https://en.cppreference.com/cpp/language/constant_initialization)
