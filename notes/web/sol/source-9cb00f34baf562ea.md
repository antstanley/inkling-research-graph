---
type: document
title: "C++ named requirements: Erasable (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/Erasable
description: Findings from the retrieved public document.
source_sha256: 7196c8b491b14399477b2102511ff0a121a1b2f15c6de6ec5a20ee7754a59347
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A type is Erasable from a container when the allocator traits destroy expression for an object of that type is well-formed. [Primary source](https://en.cppreference.com/cpp/named_req/Erasable)
- Since C++20, the default allocator's Erasable requirement also accepts arrays of scalar types or of class types with accessible destructors. [Primary source](https://en.cppreference.com/cpp/named_req/Erasable)
