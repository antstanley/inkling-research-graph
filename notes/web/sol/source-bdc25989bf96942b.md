---
type: document
title: "find_package — CMake 4.5.1 Documentation"
resource: https://cmake.org/cmake/help/latest/command/find_package.html
description: Findings from the retrieved public document.
source_sha256: 068b808fb34fa201ad4db3bca36a380f3a81d8a651231aeaf38226380a31b547
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Setting CMAKE_FIND_PACKAGE_PREFER_CONFIG to true makes CMake search Config mode first and fall back to Module mode. [Primary source](https://cmake.org/cmake/help/latest/command/find_package.html)
- The REQUIRED option makes CMake stop processing and report an error when it cannot find the requested package. [Primary source](https://cmake.org/cmake/help/latest/command/find_package.html)

## Extracted text segment 2

- Starting in CMake 3.24, find_package checks the package redirects directory first, including in Module mode. [Primary source](https://cmake.org/cmake/help/latest/command/find_package.html)
- CMake uses the first viable package configuration it finds, even when a later search path contains a newer version. [Primary source](https://cmake.org/cmake/help/latest/command/find_package.html)

## Extracted text segment 3

- Starting in CMake 4.2, find_package defaults to choosing the newest viable version among matches in directories covered by the same glob. [Primary source](https://cmake.org/cmake/help/latest/command/find_package.html)
- For CMake-script packages, CMake loads a version file alongside the candidate configuration file to check whether the package satisfies the requested version. [Primary source](https://cmake.org/cmake/help/latest/command/find_package.html)

## Extracted text segment 4

- When a version range is requested, CMake sets the standard version variables from the range's lower bound to preserve compatibility with older package configurations. [Primary source](https://cmake.org/cmake/help/latest/command/find_package.html)
- CMake resolves transitive dependencies for Common Package Specification packages through a nested find_package call that can load either a CPS package or a CMake-script package. [Primary source](https://cmake.org/cmake/help/latest/command/find_package.html)
