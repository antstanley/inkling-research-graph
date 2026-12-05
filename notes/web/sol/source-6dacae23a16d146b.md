---
type: document
title: "std::compare_strong_order_fallback - cppreference.com"
resource: https://en.cppreference.com/cpp/utility/compare/compare_strong_order_fallback
description: Findings from the retrieved public document.
source_sha256: 73fde1b4c5723957a38c19e50d1c2bb2bf8e0f687b0ac9915473f9dc56bf9d80
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The C++20 utility std::compare_strong_order_fallback returns a std::strong_ordering result even when the three-way comparison operator is unavailable. [Primary source](https://en.cppreference.com/cpp/utility/compare/compare_strong_order_fallback)
- For operands with the same decayed type, the utility prefers std::strong_order and falls back to equality and less-than comparisons when both expressions are well formed and their results model boolean-testable. [Primary source](https://en.cppreference.com/cpp/utility/compare/compare_strong_order_fallback)
