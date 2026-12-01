---
type: document
title: "C++ named requirements: TrivialClock (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/TrivialClock
description: Findings from the retrieved public document.
source_sha256: 4294328254fc9fa716fefacc0ae43fac1f21a8c6f7503fc895a4cc8610131704
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A C++ type that meets the TrivialClock requirements must provide a now() function that does not throw exceptions. [Primary source](https://en.cppreference.com/cpp/named_req/TrivialClock)
- The standard library’s steady_clock satisfies TrivialClock and provides a monotonic time source that is never adjusted. [Primary source](https://en.cppreference.com/cpp/named_req/TrivialClock)
