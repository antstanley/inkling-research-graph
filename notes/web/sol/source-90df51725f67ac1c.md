---
type: document
title: "add_subdirectory — CMake 3.14.7 Documentation"
resource: https://cmake.org/cmake/help/v3.14/command/add_subdirectory.html
description: Findings from the retrieved public document.
source_sha256: 743ded30bd0f72718e8834ef829af05b896ae2be48165701a84bc4fd417e93bb
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- CMake processes the subdirectory’s CMakeLists.txt immediately, before continuing with the current input file. [Primary source](https://cmake.org/cmake/help/v3.14/command/add_subdirectory.html)
- A dependency from the parent build brings the required subdirectory target into that build even when EXCLUDE_FROM_ALL is set. [Primary source](https://cmake.org/cmake/help/v3.14/command/add_subdirectory.html)
