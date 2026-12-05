---
type: document
title: "Concurrency support library (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/thread
description: Findings from the retrieved public document.
source_sha256: ce9e780671e09cfea4dcb13a31004a67cd3c35e0031e9c8ce7e296fa368e57c3
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- C++20 cooperative cancellation lets stop sources, tokens, and callbacks share state so an operation can receive an asynchronous request to stop. [Primary source](https://en.cppreference.com/cpp/thread)
- An atomic operation is indivisible with respect to other atomic operations on the same object. [Primary source](https://en.cppreference.com/cpp/thread)

## Extracted text segment 2

- Mutual exclusion prevents data races by keeping multiple threads from accessing a shared resource at the same time. [Primary source](https://en.cppreference.com/cpp/thread)
- A condition variable lets threads wait for another thread to signal that they can resume. [Primary source](https://en.cppreference.com/cpp/thread)
