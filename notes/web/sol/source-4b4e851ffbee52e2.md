---
type: document
title: "std::constant_wrapper, std::cw - cppreference.com"
resource: https://en.cppreference.com/cpp/utility/constant_wrapper
description: Findings from the retrieved public document.
source_sha256: 2d02ad5ddabde3766fff17575c3c2bae048976dd31b136b5793bb989c1350c04
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- C++26's std::constant_wrapper lets a function use a value passed through an argument in constant expressions, including static assertions and template arguments. [Primary source](https://en.cppreference.com/cpp/utility/constant_wrapper)
- The non-member operators apply the corresponding operation to the wrapped values and return a constant_wrapper when the result is a constant expression that can be wrapped. [Primary source](https://en.cppreference.com/cpp/utility/constant_wrapper)
