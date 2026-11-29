---
type: document
title: "実引数依存の名前探索 - cppreference.com"
resource: https://ja.cppreference.com/cpp/language/adl
description: Findings from the retrieved public document.
source_sha256: 85ae63818505c0b412cbf7dd62396ad81c71f2095dd54ca22035376a5128bea5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In the source's C++ example, argument-dependent lookup searches the std namespace and finds std::endl because the call passes std::cout. [Primary source](https://ja.cppreference.com/cpp/language/adl)
- Generic C++ code can bring std::swap into scope and call swap without qualification, allowing argument-dependent lookup to find a type-specific overload. [Primary source](https://ja.cppreference.com/cpp/language/adl)
