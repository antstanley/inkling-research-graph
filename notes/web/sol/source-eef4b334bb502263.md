---
type: document
title: "std::isxdigit(std::locale) - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/isxdigit
description: Findings from the retrieved public document.
source_sha256: 76e2bca94f6cb717ccf5251d970ae2ab394d01cce80917058b9faa9b24ee193a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The locale overload of std::isxdigit uses the supplied locale's std::ctype facet to determine whether a character is a hexadecimal digit. [Primary source](https://en.cppreference.com/cpp/locale/isxdigit)
- The example shows a custom wide-character facet that classifies the first six lowercase Greek letters as hexadecimal digits. [Primary source](https://en.cppreference.com/cpp/locale/isxdigit)
