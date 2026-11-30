---
type: document
title: "std::current_exception - cppreference.com"
resource: https://en.cppreference.com/cpp/error/current_exception
description: Findings from the retrieved public document.
source_sha256: 6a6c7e79df9693aa0eee4f9dd746842cbaa08e1364e8028f62025bddd33e5413
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- During exception handling, std::current_exception returns an std::exception_ptr that holds either a copy of the current exception or a reference to it, depending on the implementation. [Primary source](https://en.cppreference.com/cpp/error/current_exception)
- Calling std::current_exception outside active exception handling returns an empty std::exception_ptr. [Primary source](https://en.cppreference.com/cpp/error/current_exception)
