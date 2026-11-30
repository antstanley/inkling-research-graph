---
type: document
title: "new expression - cppreference.com"
resource: https://en.cppreference.com/cpp/language/new
description: Findings from the retrieved public document.
source_sha256: 863193f4df6d63c24a984cba8b606ea1c64c2df586343c29c5c0754e3bd6a678
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A C++ new expression creates and initializes objects with dynamic storage duration, so they can outlive the scope where they were created. [Primary source](https://en.cppreference.com/cpp/language/new)
- When a C++ new expression successfully creates an array, it returns a pointer to the array's first element. [Primary source](https://en.cppreference.com/cpp/language/new)

## Extracted text segment 2

- Standard non-allocating placement new constructs an object in storage supplied by the caller. [Primary source](https://en.cppreference.com/cpp/language/new)
- If initialization in a new expression throws, a suitable matching deallocation function, when found, releases the storage before the exception propagates. [Primary source](https://en.cppreference.com/cpp/language/new)
