---
type: document
title: "std::isalpha(std::locale) - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/isalpha
description: Findings from the retrieved public document.
source_sha256: 3065dd361f0eaa29a15d6dfdd7826cf9c877419ecef741de7a1a263a86eed122
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The locale-aware std::isalpha overload uses the supplied locale's std::ctype facet to determine whether a character is alphabetic. [Primary source](https://en.cppreference.com/cpp/locale/isalpha)
- Cppreference shows a possible result in which the Cyrillic capital letter Я is classified as alphabetic in en_US.UTF8 and returns false in the C locale. [Primary source](https://en.cppreference.com/cpp/locale/isalpha)
