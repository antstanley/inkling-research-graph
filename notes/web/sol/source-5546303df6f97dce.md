---
type: document
title: "std::uncaught_exception, std::uncaught_exceptions - cppreference.com"
resource: https://en.cppreference.com/cpp/error/uncaught_exception
description: Findings from the retrieved public document.
source_sha256: 1a880f6d2565887edaf29a7af65680f788d62c0db68f67bcded8f14972707bf2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- std::uncaught_exceptions returns the number of uncaught exception objects in the current thread. [Primary source](https://en.cppreference.com/cpp/error/uncaught_exception)
- Boost.Log uses a guard that records the uncaught exception count at construction and checks it at destruction to decide whether to emit output. [Primary source](https://en.cppreference.com/cpp/error/uncaught_exception)
