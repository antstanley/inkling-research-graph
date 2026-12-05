---
type: document
title: "std::isalnum(std::locale) - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/isalnum
description: Findings from the retrieved public document.
source_sha256: 722c7b4b1b7f292750a3a9664a2699399127a2b204f3450cec587455209b092f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The locale-aware overload of std::isalnum uses the supplied locale’s std::ctype facet to classify a character. [Primary source](https://en.cppreference.com/cpp/locale/isalnum)
- In cppreference’s OS-specific example, std::isalnum returns false for the aleph symbol in the C locale and true in en_US.UTF-8. [Primary source](https://en.cppreference.com/cpp/locale/isalnum)
