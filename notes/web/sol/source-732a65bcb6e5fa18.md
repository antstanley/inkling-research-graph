---
type: document
title: "std::isdigit(std::locale) - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/isdigit
description: Findings from the retrieved public document.
source_sha256: f96998ebe10460fe4f1cf6e8c0c80733301029812359ad0dd55d02091ebb62a9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The locale overload of std::isdigit uses the supplied locale's std::ctype facet to decide whether a character is a digit. [Primary source](https://en.cppreference.com/cpp/locale/isdigit)
- The source's example shows a custom wide-character facet classifying the Japanese numerals 一, 二, and 三 as digits. [Primary source](https://en.cppreference.com/cpp/locale/isdigit)
