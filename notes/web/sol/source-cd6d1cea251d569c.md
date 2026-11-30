---
type: document
title: "C++ named requirements: AllocatorAwareContainer (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/AllocatorAwareContainer
description: Findings from the retrieved public document.
source_sha256: 9acd0bee53cf55f1f3359e25248a164cb905261770a11fc22694bde61a79d4af
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- An allocator-aware container stores an allocator instance and uses it to allocate and deallocate memory. [Primary source](https://en.cppreference.com/cpp/named_req/AllocatorAwareContainer)
- Move constructors without an explicit allocator move-construct the allocator from the source container’s allocator. [Primary source](https://en.cppreference.com/cpp/named_req/AllocatorAwareContainer)
