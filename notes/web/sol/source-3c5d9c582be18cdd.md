---
type: document
title: "std::locale::~locale - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/locale/~locale
description: Findings from the retrieved public document.
source_sha256: ef464d4da7c0e2a1b052b407ba00f00616caa04a62c30856e2351b9aa627db6e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The non-virtual std::locale destructor decrements the reference count of every facet held by the locale. [Primary source](https://en.cppreference.com/cpp/locale/locale/~locale)
- The std::locale destructor deletes facets whose reference counts drop to zero. [Primary source](https://en.cppreference.com/cpp/locale/locale/~locale)
