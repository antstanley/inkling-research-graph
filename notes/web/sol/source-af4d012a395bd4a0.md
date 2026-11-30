---
type: document
title: "std::latch - cppreference.com"
resource: https://cppreference.com/cpp/thread/latch
description: Findings from the retrieved public document.
source_sha256: 231a48f9973ab57bb8794345364dbd8f7a38edf83aa7c30ec6348daebaa8ab4e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- C++20 std::latch uses a countdown counter to synchronize threads at a single-use barrier. [Primary source](https://cppreference.com/cpp/thread/latch)
- The latch wait operation blocks until the counter reaches zero. [Primary source](https://cppreference.com/cpp/thread/latch)
