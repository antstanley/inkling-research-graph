---
type: document
title: "std::forward - cppreference.com"
resource: https://en.cppreference.com/cpp/utility/forward
description: Findings from the retrieved public document.
source_sha256: af71c877f4d73e8d9d2e265aa4f87caf1f037a8dd472674761985eeaad60bd59
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In a C++ wrapper, std::forward preserves the caller's argument value category when passing a forwarding reference to another function. [Primary source](https://en.cppreference.com/cpp/utility/forward)
- Instantiating the rvalue overload of std::forward with an lvalue reference type causes a compile-time error. [Primary source](https://en.cppreference.com/cpp/utility/forward)
