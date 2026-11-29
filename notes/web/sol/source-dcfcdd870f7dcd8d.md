---
type: document
title: "std::exception::what - cppreference.com"
resource: https://ja.cppreference.com/cpp/error/exception/what
description: Findings from the retrieved public document.
source_sha256: 7603ddb6030e97f41410a980332be350f6f2583ac467eb6ed0084fd922332510
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Before C++11, std::exception::what used the empty throw() exception specification. [Primary source](https://ja.cppreference.com/cpp/error/exception/what)
- From C++11 onward, std::exception::what is declared noexcept and returns a pointer to a descriptive string. [Primary source](https://ja.cppreference.com/cpp/error/exception/what)
