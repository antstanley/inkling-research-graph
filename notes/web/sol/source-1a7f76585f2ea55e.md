---
type: document
title: "名前付き要件: MoveConstructible (C++11以上) - cppreference.com"
resource: https://ja.cppreference.com/cpp/named_req/MoveConstructible
description: Findings from the retrieved public document.
source_sha256: 831ae9b490c0a8a788bbe07c0aedf0b0761e19913ecce9172778466e1b86b417
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- MoveConstructible requires the constructed object to have a value equivalent to the source rvalue's value before initialization. [Primary source](https://ja.cppreference.com/cpp/named_req/MoveConstructible)
- A copy constructor that takes a const T& can bind to an rvalue and allow a class to satisfy MoveConstructible. [Primary source](https://ja.cppreference.com/cpp/named_req/MoveConstructible)
