---
type: document
title: "std::ispunct(std::locale) - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/ispunct
description: Findings from the retrieved public document.
source_sha256: 2a738cfa3a57a60cd0d5fa84960c48005734f467644fb836ffb2739b4f6247a6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The locale-aware overload of std::ispunct uses the supplied locale's std::ctype facet to classify a character as punctuation. [Primary source](https://en.cppreference.com/cpp/locale/ispunct)
- Cppreference's OS-specific example shows a possible result in which the upside-down ampersand is classified as punctuation in en_US.UTF-8 and as nonpunctuation in the C locale. [Primary source](https://en.cppreference.com/cpp/locale/ispunct)
