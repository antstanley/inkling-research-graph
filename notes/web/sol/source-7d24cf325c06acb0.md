---
type: document
title: "Feature testing (since C++20) - cppreference.com"
resource: https://cppreference.com/cpp/feature_test
description: Findings from the retrieved public document.
source_sha256: e95877dc85d70a6d941edaba30c6e2a0ff00c45459f1e14d823a9cee0f957d4e
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- C++ feature-test macros provide a portable way to detect support for language and library features introduced in C++11 or later. [Primary source](https://cppreference.com/cpp/feature_test)
- A language feature-test macro expands to an integer literal that encodes the year and month the feature entered the C++ working draft. [Primary source](https://cppreference.com/cpp/feature_test)

## Extracted text segment 2

- C++ standard library feature-test macros let code check whether the current implementation supports a particular library feature. [Primary source](https://cppreference.com/cpp/feature_test)
- Each library feature-test macro expands to an integer literal that encodes the year and month when the feature entered the working draft. [Primary source](https://cppreference.com/cpp/feature_test)

## Extracted text segment 3

- The source lists std and std.compat as standard library modules in C++23. [Primary source](https://cppreference.com/cpp/feature_test)
- The source describes std::inplace_vector as a C++26 vector whose size can change within a fixed capacity. [Primary source](https://cppreference.com/cpp/feature_test)

## Extracted text segment 4

- The source lists support for the SI prefixes introduced in 2022 as a C++26 library feature. [Primary source](https://cppreference.com/cpp/feature_test)
- The source describes a C++11-compatible program that reports C++ compiler features and attributes. [Primary source](https://cppreference.com/cpp/feature_test)

## Extracted text segment 5

- The code marks a compiler feature as supported when its reported value meets or exceeds the expected standard value. [Primary source](https://cppreference.com/cpp/feature_test)
- The C++20 core feature table records 202002L as the expected value for the concepts feature-test macro. [Primary source](https://cppreference.com/cpp/feature_test)

## Extracted text segment 6

- The C++23 core feature table assigns version value 202106L to the feature-test macro for if consteval. [Primary source](https://cppreference.com/cpp/feature_test)
- The C++26 library feature table assigns version value 202411L to the constexpr atomic feature-test macro. [Primary source](https://cppreference.com/cpp/feature_test)

## Extracted text segment 7

- The program can report core and library feature-test macros by C++ revision or combine them through the latest selected revision. [Primary source](https://cppreference.com/cpp/feature_test)
- The source's example output reports support for 43 of 64 C++23 library features. [Primary source](https://cppreference.com/cpp/feature_test)
