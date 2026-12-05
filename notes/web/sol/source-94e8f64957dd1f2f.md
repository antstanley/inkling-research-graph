---
type: document
title: "std::localeconv - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/localeconv
description: Findings from the retrieved public document.
source_sha256: 69cdcf596cb31f6f7725e35cd8c3ca97b99bc3d5f1faf156d59a71c1f4831178
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- std::localeconv returns a pointer to a static std::lconv object that describes numeric and monetary formatting for the current C locale. [Primary source](https://en.cppreference.com/cpp/locale/localeconv)
- Calling std::localeconv from different threads without synchronization results in undefined behavior because the function modifies a static object. [Primary source](https://en.cppreference.com/cpp/locale/localeconv)
