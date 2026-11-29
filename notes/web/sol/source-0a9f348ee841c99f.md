---
type: document
title: "assert - cppreference.com"
resource: https://pt.cppreference.com/cpp/error/assert
description: Findings from the retrieved public document.
source_sha256: 050a3c11badf536414d5908a4feee8e072982b94febdc1029dc86a167bb03096
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The C++ assert macro has no effect when NDEBUG is defined at the point where cassert is included. [Primary source](https://pt.cppreference.com/cpp/error/assert)
- An enabled assert whose argument evaluates to zero writes diagnostic information to standard error and calls std::abort. [Primary source](https://pt.cppreference.com/cpp/error/assert)
