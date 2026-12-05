---
type: document
title: "ExternalProject — CMake 3.14.7 Documentation"
resource: https://cmake.org/cmake/help/v3.14/module/ExternalProject.html
description: Findings from the retrieved public document.
source_sha256: 986b0d8c40a592b992052ee8dd9f97d1e19fc84261dceac5137e891f4b2382d2
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- CMake's ExternalProject_Add creates a custom target that manages downloading, updating, patching, configuring, building, installing, and testing an external project. [Primary source](https://cmake.org/cmake/help/v3.14/module/ExternalProject.html)
- CMake checks an external project's downloaded archive against the expected hash supplied through URL_HASH and can reuse a local archive when its hash matches. [Primary source](https://cmake.org/cmake/help/v3.14/module/ExternalProject.html)

## Extracted text segment 2

- CMake configures an external project after its download and update steps. [Primary source](https://cmake.org/cmake/help/v3.14/module/ExternalProject.html)
- ExternalProject_Get_Property stores retrieved property values in variables named after those properties. [Primary source](https://cmake.org/cmake/help/v3.14/module/ExternalProject.html)

## Extracted text segment 3

- ExternalProject_Add_Step() adds a custom step to an external project already declared with ExternalProject_Add(). [Primary source](https://cmake.org/cmake/help/v3.14/module/ExternalProject.html)
- ExternalProject_Add_StepTargets() turns selected steps into targets that can be run manually or used as dependencies by other targets. [Primary source](https://cmake.org/cmake/help/v3.14/module/ExternalProject.html)
