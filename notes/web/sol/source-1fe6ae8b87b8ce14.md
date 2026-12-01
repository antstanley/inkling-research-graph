---
type: document
title: "C++ named requirements: MoveInsertable (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/MoveInsertable
description: Findings from the retrieved public document.
source_sha256: fc766b2fe1c01a906698c854665015d3e8fa27dce12b43f9d66c28a2f52effc1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- MoveInsertable requires a well-formed allocator construction that leaves the new element with a value equivalent to the rvalue’s value before construction. [Primary source](https://en.cppreference.com/cpp/named_req/MoveInsertable)
- With the standard allocator, a copy constructor that takes a const reference can satisfy MoveInsertable by accepting an rvalue. [Primary source](https://en.cppreference.com/cpp/named_req/MoveInsertable)
