---
type: document
title: "C++ named requirements: RangeAdaptorClosureObject (since C++20) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/RangeAdaptorClosureObject
description: Findings from the retrieved public document.
source_sha256: b3fb299eb8d8ee0c4bc8353935101e440e4b464f4133690c9f8e360d91481b34
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Piping a range into a range adaptor closure object is equivalent to calling the closure directly with that range. [Primary source](https://en.cppreference.com/cpp/named_req/RangeAdaptorClosureObject)
- Chaining two range adaptor closures creates a new closure that stores copies of both and applies them in left-to-right order. [Primary source](https://en.cppreference.com/cpp/named_req/RangeAdaptorClosureObject)
