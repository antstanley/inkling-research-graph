---
type: document
title: "std::get_terminate - cppreference.com"
resource: https://en.cppreference.com/cpp/error/get_terminate
description: Findings from the retrieved public document.
source_sha256: e02572256da46d7237afc795c6066f2ebedd22701f0d9f4b03db1265f1673204
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In C++11 and later, std::get_terminate returns the currently installed termination handler, which can be null. [Primary source](https://en.cppreference.com/cpp/error/get_terminate)
- The reference specifies that std::get_terminate is thread-safe and that a prior call to std::set_terminate synchronizes with it. [Primary source](https://en.cppreference.com/cpp/error/get_terminate)
