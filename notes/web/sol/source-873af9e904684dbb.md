---
type: document
title: "From qmake to CMake: A Nontrivial Case Study | Amir Masoud Abdol’s Personal Website"
resource: https://www.amirmasoudabdol.name/qmake-to-cmake/
description: Findings from the retrieved public document.
source_sha256: 0dfb83c3f72a83ea4685fe763aa293ebaec2a9002d4dc38e704b476c2ea87512
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The case study describes how JASP migrated its build and deployment from qmake to CMake and used Conan to manage dependencies across platforms and architectures. [Primary source](https://www.amirmasoudabdol.name/qmake-to-cmake/)
- JASP runs statistical analyses in R and returns the results to its graphical interface as JSON objects. [Primary source](https://www.amirmasoudabdol.name/qmake-to-cmake/)

## Extracted text segment 2

- JASP uses Conan.cmake to select the Conan installation command based on the architecture, build type, and target properties. [Primary source](https://www.amirmasoudabdol.name/qmake-to-cmake/)
- On Windows, JASP builds R-Interface with a GCC-compatible compiler and links the resulting DLL to the JASP executable built with MSVC. [Primary source](https://www.amirmasoudabdol.name/qmake-to-cmake/)

## Extracted text segment 3

- The article reports that JASP’s Windows R interface had to link against Boost built in the MSYS environment. [Primary source](https://www.amirmasoudabdol.name/qmake-to-cmake/)
- JASP used Conan, CMake FetchContent, and direct repository downloads to obtain its dependencies. [Primary source](https://www.amirmasoudabdol.name/qmake-to-cmake/)
