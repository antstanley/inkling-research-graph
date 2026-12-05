---
type: document
title: "std::atomic_ref - cppreference.com"
resource: https://cppreference.com/cpp/atomic/atomic_ref
description: Findings from the retrieved public document.
source_sha256: 9bbd6ac179f6757b788c9f79245c939ae2786ca69f9cefa329bc4a358d24fe5d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- C++20 introduced std::atomic_ref to perform atomic operations on an existing object by reference. [Primary source](https://cppreference.com/cpp/atomic/atomic_ref)
- While any std::atomic_ref refers to an object, all access to that object must go through the std::atomic_ref instances that refer to it. [Primary source](https://cppreference.com/cpp/atomic/atomic_ref)
