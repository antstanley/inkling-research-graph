---
type: document
title: "std::forward_like - cppreference.com"
resource: https://en.cppreference.com/cpp/utility/forward_like
description: Findings from the retrieved public document.
source_sha256: 5a85efab337ff8caa75e055a6d297a8312621b74a0b140fc4f706e100d4017fc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- std::forward_like returns an lvalue reference when T is an lvalue reference and an rvalue reference otherwise. [Primary source](https://en.cppreference.com/cpp/utility/forward_like)
- std::forward_like uses the merge model to adapt indirectly accessed objects, preserving their existing const qualification and adding const when the owner is const. [Primary source](https://en.cppreference.com/cpp/utility/forward_like)
