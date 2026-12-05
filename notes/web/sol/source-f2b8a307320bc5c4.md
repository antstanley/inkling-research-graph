---
type: document
title: "FetchContent — CMake 4.5.1 Documentation"
resource: https://cmake.org/cmake/help/latest/module/FetchContent.html
description: Findings from the retrieved public document.
source_sha256: 9ccb6f4adcfd3b34b94859ac72c5307cba6d0b59bc4669e2cb5803acce99550e
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- CMake's FetchContent makes dependencies available during configuration so commands such as add_subdirectory() can use them in the same configure step. [Primary source](https://cmake.org/cmake/help/latest/module/FetchContent.html)
- FetchContent uses the first declaration for a dependency across the project hierarchy, so a parent project can set the dependency details before a child project declares it. [Primary source](https://cmake.org/cmake/help/latest/module/FetchContent.html)

## Extracted text segment 2

- FetchContent_MakeAvailable() adds populated content to the main build through add_subdirectory() when the selected source directory contains a CMakeLists.txt file. [Primary source](https://cmake.org/cmake/help/latest/module/FetchContent.html)
- FetchContent_GetProperties() can retrieve a dependency's recorded source and binary directories and report whether its population was processed during the current configure run. [Primary source](https://cmake.org/cmake/help/latest/module/FetchContent.html)

## Extracted text segment 3

- In CMake, FETCHCONTENT_BASE_DIR sets the parent directory for all FetchContent population directories. [Primary source](https://cmake.org/cmake/help/latest/module/FetchContent.html)
- FetchContent's SOURCE_SUBDIR option lets a project specify where to find a dependency's CMakeLists.txt when it is below the source tree root. [Primary source](https://cmake.org/cmake/help/latest/module/FetchContent.html)

## Extracted text segment 4

- In the CMake example, projA controls which version of the shared dependency projD is used by declaring its FetchContent details before either child project does. [Primary source](https://cmake.org/cmake/help/latest/module/FetchContent.html)
- CMake can download and unpack toolchain files before the project() command runs, making a selected toolchain available on the first configuration. [Primary source](https://cmake.org/cmake/help/latest/module/FetchContent.html)
