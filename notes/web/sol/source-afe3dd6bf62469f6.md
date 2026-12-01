---
type: document
title: "std::is_default_constructible, std::is_trivially_default_constructible, std::is_nothrow_default_constructible - cppreference.com"
resource: https://en.cppreference.com/cpp/types/is_default_constructible
description: Findings from the retrieved public document.
source_sha256: cb4c5ea3e3efb9de75f0ca2459a208bb56c661b9d7a41d9c3d9bf6f4a179efed
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The C++ trait std::is_default_constructible tests whether a type can be direct-initialized with zero arguments. [Primary source](https://en.cppreference.com/cpp/types/is_default_constructible)
- Cppreference notes that many implementations of std::is_nothrow_default_constructible also check whether the destructor can throw. [Primary source](https://en.cppreference.com/cpp/types/is_default_constructible)
