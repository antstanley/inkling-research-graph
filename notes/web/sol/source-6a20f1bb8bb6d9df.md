---
type: document
title: "std::time_get - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/time_get
description: Findings from the retrieved public document.
source_sha256: 9742b18dddb2b517e92838e692ea5418c8e65cc56b8c52e96e13261b697d3a18
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The std::get_time manipulator uses the input stream’s locale-specific std::time_get facet to parse text into a std::tm object. [Primary source](https://en.cppreference.com/cpp/locale/time_get)
- The C++ standard library guarantees std::time_get specializations for parsing both narrow and wide date and time strings. [Primary source](https://en.cppreference.com/cpp/locale/time_get)
