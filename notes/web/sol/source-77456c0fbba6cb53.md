---
type: document
title: "Concurrency support library (since C++11) - cppreference.com"
resource: https://cppreference.com/cpp/thread
description: Findings from the retrieved public document.
source_sha256: ce9e780671e09cfea4dcb13a31004a67cd3c35e0031e9c8ce7e296fa368e57c3
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- C++ cooperative cancellation uses a shared stop state to let a stop source, stop token, and stop callback coordinate an asynchronous request to stop an operation. [Primary source](https://cppreference.com/cpp/thread)
- C++ atomic operations on the same object are indivisible with respect to one another. [Primary source](https://cppreference.com/cpp/thread)

## Extracted text segment 2

- Mutual exclusion prevents data races by keeping multiple threads from accessing a shared resource at the same time. [Primary source](https://cppreference.com/cpp/thread)
- A condition variable lets threads wait for a notification from another thread before proceeding, with an optional timeout. [Primary source](https://cppreference.com/cpp/thread)
