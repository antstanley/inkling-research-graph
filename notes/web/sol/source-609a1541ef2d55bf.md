---
type: document
title: "std::make_exception_ptr - cppreference.com"
resource: https://en.cppreference.com/cpp/error/make_exception_ptr
description: Findings from the retrieved public document.
source_sha256: 2dd385e28d8374274f24329ebf2a482008f4ffffa5bc728343d0ee7b843f21cf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- std::make_exception_ptr creates a std::exception_ptr that refers to a copy of the supplied exception object. [Primary source](https://en.cppreference.com/cpp/error/make_exception_ptr)
- std::make_exception_ptr takes its exception argument by value, so passing a derived exception through a base-class reference can slice away the derived part. [Primary source](https://en.cppreference.com/cpp/error/make_exception_ptr)
