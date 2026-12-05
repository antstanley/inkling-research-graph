---
type: document
title: "INTERFACE_INCLUDE_DIRECTORIES — CMake 4.5.1 Documentation"
resource: https://cmake.org/cmake/help/latest/prop_tgt/INTERFACE_INCLUDE_DIRECTORIES.html
description: Findings from the retrieved public document.
source_sha256: b4e27346bf3cf5b246dbaa0a76306df17a425d54ae66fac5741d74bdef538160
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- CMake reads INTERFACE_INCLUDE_DIRECTORIES from linked target dependencies to determine the consumer's build properties. [Primary source](https://cmake.org/cmake/help/latest/prop_tgt/INTERFACE_INCLUDE_DIRECTORIES.html)
- INSTALL_INTERFACE specifies include directories for headers shipped with the target itself. Transitive dependencies declare their own header locations through INTERFACE_INCLUDE_DIRECTORIES. [Primary source](https://cmake.org/cmake/help/latest/prop_tgt/INTERFACE_INCLUDE_DIRECTORIES.html)
