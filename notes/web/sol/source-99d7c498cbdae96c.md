---
type: document
title: "std::exception_ptr - cppreference.com"
resource: https://en.cppreference.com/cpp/error/exception_ptr
description: Findings from the retrieved public document.
source_sha256: ceab5436a5286c061a611ddf345927c9550853d1f1f502e8fa2615837d418ee3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A std::exception_ptr can carry a captured exception to another thread, where the exception can be rethrown and caught. [Primary source](https://en.cppreference.com/cpp/error/exception_ptr)
- A captured exception object stays alive as long as at least one std::exception_ptr refers to it. [Primary source](https://en.cppreference.com/cpp/error/exception_ptr)
