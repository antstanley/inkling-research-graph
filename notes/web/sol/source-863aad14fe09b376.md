---
type: document
title: "std::atomic_flag - cppreference.com"
resource: https://cppreference.com/cpp/atomic/atomic_flag
description: Findings from the retrieved public document.
source_sha256: 021d4d4408519f1580d7807f09c2ad30d93c6ee04d87bd3d7e737171736c0530
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- C++11 introduced std::atomic_flag, an atomic Boolean type guaranteed to be lock-free. [Primary source](https://cppreference.com/cpp/atomic/atomic_flag)
- The test_and_set member function atomically sets the flag to true and returns its prior value. [Primary source](https://cppreference.com/cpp/atomic/atomic_flag)
