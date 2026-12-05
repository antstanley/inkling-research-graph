---
type: document
title: "Lambda expressions (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/language/lambda
description: Findings from the retrieved public document.
source_sha256: 78e64a7ec4e45fcbd1a7710102557e883cf6854472616d180fb8cf23c77adb36
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- A C++ lambda expression creates an unnamed function object that can capture variables from its enclosing scope. [Primary source](https://en.cppreference.com/cpp/language/lambda)
- A lambda accesses its stored copy for a by-copy capture and the original object for a by-reference capture. [Primary source](https://en.cppreference.com/cpp/language/lambda)

## Extracted text segment 2

- Since C++20, a lambda whose syntax specifies no captures has a closure type with a defaulted default constructor. [Primary source](https://en.cppreference.com/cpp/language/lambda)
- When a C++ lambda captures entities by copy, its closure stores those copies in unnamed non-static data members. [Primary source](https://en.cppreference.com/cpp/language/lambda)

## Extracted text segment 3

- When a C++ lambda odr-uses an entity captured by copy, it accesses the corresponding member of its closure object. [Primary source](https://en.cppreference.com/cpp/language/lambda)
- Since C++17, a lambda can capture the enclosing object by value using *this. [Primary source](https://en.cppreference.com/cpp/language/lambda)

## Extracted text segment 4

- The C++17 correction limits each specifier to one occurrence in a lambda's specifier sequence. [Primary source](https://en.cppreference.com/cpp/language/lambda)
- The source describes std::move_only_function as a C++23 move-only callable wrapper that supports qualifiers in its call signature. [Primary source](https://en.cppreference.com/cpp/language/lambda)
