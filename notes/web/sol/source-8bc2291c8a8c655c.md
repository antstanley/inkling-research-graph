---
type: document
title: "std::locale::operator= - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/locale/operator%3D
description: Findings from the retrieved public document.
source_sha256: 0b0d43e8620bd41b81d1b7b96697aa379abc158b2920d0ae67f8e70812e85aa3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Copy assignment of a C++ locale replaces the destination's contents with a copy of the source locale and returns a reference to the destination. [Primary source](https://en.cppreference.com/cpp/locale/locale/operator%3D)
- Locale copy assignment increments the reference counts of the source locale's facets and decrements those of the destination's former facets, deleting any former facet whose count reaches zero. [Primary source](https://en.cppreference.com/cpp/locale/locale/operator%3D)
