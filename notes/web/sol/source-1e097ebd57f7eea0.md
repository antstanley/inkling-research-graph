---
type: document
title: "std::memory_order - cppreference.com"
resource: https://cppreference.com/cpp/atomic/memory_order
description: Findings from the retrieved public document.
source_sha256: a34a63ed8ef7c930a344742f54bc49f0b944b46fc2d1b801bfd3b8174893d355
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- C++ std::memory_order controls how memory accesses, including non-atomic accesses, are ordered around an atomic operation. [Primary source](https://cppreference.com/cpp/atomic/memory_order)
- Each atomic variable has its own total order of modifications. [Primary source](https://cppreference.com/cpp/atomic/memory_order)

## Extracted text segment 2

- In C++, relaxed atomic operations guarantee atomicity and preserve each atomic object's modification order. [Primary source](https://cppreference.com/cpp/atomic/memory_order)
- An acquire load synchronizes with a release store when it reads the value written by that store to the same atomic variable. [Primary source](https://cppreference.com/cpp/atomic/memory_order)

## Extracted text segment 3

- C++ places all memory_order_seq_cst operations, including fences, in a single total order. [Primary source](https://cppreference.com/cpp/atomic/memory_order)
- Within a C++ thread, volatile reads and writes preserve their order relative to observable side effects sequenced before or after them. [Primary source](https://cppreference.com/cpp/atomic/memory_order)
