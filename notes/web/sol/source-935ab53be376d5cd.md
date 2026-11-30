---
type: document
title: "std::isblank(std::locale) - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/isblank
description: Findings from the retrieved public document.
source_sha256: b041bffaa545af149aeb93c1525695edc42f56b333e14723b3834dd4988758a0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The C++ locale overload of std::isblank uses the supplied locale's std::ctype facet to classify the character. [Primary source](https://en.cppreference.com/cpp/locale/isblank)
- The source shows possible output where std::isblank returns false for the ideographic space in the C locale and true in en_US.UTF-8. [Primary source](https://en.cppreference.com/cpp/locale/isblank)
