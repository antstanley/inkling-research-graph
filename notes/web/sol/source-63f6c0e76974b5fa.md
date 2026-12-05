---
type: document
title: "std::islower(std::locale) - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/islower
description: Findings from the retrieved public document.
source_sha256: ff27b47e52015629040395a00e0c80e2dad4bf4f2cbbc1bc1527fc168cf18b75
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The locale overload of std::islower uses the supplied locale's std::ctype facet to classify a character as lowercase. [Primary source](https://en.cppreference.com/cpp/locale/islower)
- Cppreference shows a possible result in which std::islower returns false for Greek small letter pi in the C locale and true in the en_US.UTF8 locale. [Primary source](https://en.cppreference.com/cpp/locale/islower)
