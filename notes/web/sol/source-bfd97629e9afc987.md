---
type: document
title: "std::isupper(std::locale) - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/isupper
description: Findings from the retrieved public document.
source_sha256: c5e00d35b7332792b4b8add47f5a9cea99cf06f49bc5db01ac28ed91757311c8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The locale-aware std::isupper checks whether the supplied locale’s std::ctype facet classifies a character as uppercase alphabetic. [Primary source](https://en.cppreference.com/cpp/locale/isupper)
- In cppreference’s sample output, std::isupper returns false for Þ in the C locale and true in the en_US.UTF8 locale. [Primary source](https://en.cppreference.com/cpp/locale/isupper)
