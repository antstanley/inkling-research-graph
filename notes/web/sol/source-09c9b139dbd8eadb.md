---
type: document
title: "std::experimental::scope_success - cppreference.com"
resource: https://cppreference.com/cpp/experimental/scope_success
description: Findings from the retrieved public document.
source_sha256: 80968eb7537563d26ac70d36d0f65e5e54f187ec113b4d2f80d8866c9a651cb8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- An active std::experimental::scope_success guard calls its stored exit function when the scope exits normally. [Primary source](https://cppreference.com/cpp/experimental/scope_success)
- The guard uses a count of uncaught exceptions to detect whether its destructor runs during stack unwinding. [Primary source](https://cppreference.com/cpp/experimental/scope_success)
