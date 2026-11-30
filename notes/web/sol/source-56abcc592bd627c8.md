---
type: document
title: "INTERFACE_COMPILE_FEATURES — CMake 4.5.1 Documentation"
resource: https://cmake.org/cmake/help/latest/prop_tgt/INTERFACE_COMPILE_FEATURES.html
description: Findings from the retrieved public document.
source_sha256: 7c20d7fe225ae72b14a4fce7c89af692cb98b62a27dae9ca1adfecdc4ec6f3fd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A library can use INTERFACE_COMPILE_FEATURES to declare the compile features consumers need when compiling against its headers. [Primary source](https://cmake.org/cmake/help/latest/prop_tgt/INTERFACE_COMPILE_FEATURES.html)
- When dependencies are declared with target_link_libraries(), CMake reads INTERFACE_COMPILE_FEATURES from those dependencies to determine the consumer's build properties. [Primary source](https://cmake.org/cmake/help/latest/prop_tgt/INTERFACE_COMPILE_FEATURES.html)
