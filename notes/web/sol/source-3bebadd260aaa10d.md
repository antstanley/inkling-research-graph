---
type: document
title: "target_link_libraries — CMake 4.5.1 Documentation"
resource: https://cmake.org/cmake/help/latest/command/target_link_libraries.html
description: Findings from the retrieved public document.
source_sha256: 2e30fc687f46166e90ed5839755cc2dc2476ce6ab21bc1b1a82409889fb348f8
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- CMake's target_link_libraries command propagates usage requirements from linked library targets, and those requirements affect how the consuming target's sources are compiled. [Primary source](https://cmake.org/cmake/help/latest/command/target_link_libraries.html)
- With the unscoped target_link_libraries signature, CMake includes a target's library dependencies on the link line of a downstream target by default. [Primary source](https://cmake.org/cmake/help/latest/command/target_link_libraries.html)

## Extracted text segment 2

- When a target links to a static library in a dependency cycle, CMake repeats the entire group of libraries in that cycle on the link line. [Primary source](https://cmake.org/cmake/help/latest/command/target_link_libraries.html)
- Absolute dependency paths in INTERFACE_LINK_LIBRARIES embed library locations from the build machine in the installed package. [Primary source](https://cmake.org/cmake/help/latest/command/target_link_libraries.html)
