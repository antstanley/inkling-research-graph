---
type: document
title: "Storage class specifiers - cppreference.com"
resource: https://en.cppreference.com/cpp/language/storage_duration
description: Findings from the retrieved public document.
source_sha256: 6ee5c0050909f3e925a65ab7d42175f42debd0a15dfd27c5ea6aea955f7dc2d7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- In C++, storage class specifiers and a name's scope together determine its storage duration and linkage. [Primary source](https://en.cppreference.com/cpp/language/storage_duration)
- A C++ variable declared with thread_local has a distinct object or reference in each thread. [Primary source](https://en.cppreference.com/cpp/language/storage_duration)

## Extracted text segment 2

- Since C++11, auto indicates that the compiler should deduce the type. [Primary source](https://en.cppreference.com/cpp/language/storage_duration)
- The source’s example shows two worker threads each incrementing their own thread-local counter to 2 while the main thread’s counter stays at 1. [Primary source](https://en.cppreference.com/cpp/language/storage_duration)
