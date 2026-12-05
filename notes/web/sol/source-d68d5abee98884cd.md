---
type: document
title: "std::to_chars_result - cppreference.com"
resource: https://en.cppreference.com/cpp/utility/to_chars_result
description: Findings from the retrieved public document.
source_sha256: f5e1bbf1972df55f6e30be70b6ade6059d03158c2d0182e1150225200064408b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Since C++17, std::to_chars returns a std::to_chars_result containing a character pointer and a std::errc error code. [Primary source](https://en.cppreference.com/cpp/utility/to_chars_result)
- Since C++26, std::to_chars_result has an explicit Boolean conversion that returns true when its error code equals a default-initialized std::errc. [Primary source](https://en.cppreference.com/cpp/utility/to_chars_result)
