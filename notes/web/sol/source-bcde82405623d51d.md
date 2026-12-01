---
type: document
title: "std::from_chars - cppreference.com"
resource: https://en.cppreference.com/cpp/utility/from_chars
description: Findings from the retrieved public document.
source_sha256: 6a3a7573127d3f55660f471110ecc6f5f31af4b626ba0f663dd149aa51af129a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- std::from_chars parses numbers independently of the locale, without allocating memory or throwing exceptions. [Primary source](https://en.cppreference.com/cpp/utility/from_chars)
- On success, std::from_chars returns a pointer to the first unmatched character, or the end of the input range if every character matches. [Primary source](https://en.cppreference.com/cpp/utility/from_chars)
