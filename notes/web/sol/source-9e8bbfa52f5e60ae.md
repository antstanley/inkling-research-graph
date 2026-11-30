---
type: document
title: "Overload resolution - cppreference.com"
resource: https://cppreference.com/cpp/language/overload_resolution
description: Findings from the retrieved public document.
source_sha256: 6905ffd50f9ecbe67867f23cef5c245ba80c88711db9da6e57d1a955eeac4639
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- C++ overload resolution builds a candidate set, filters it to viable functions, and seeks a single best match, potentially by ranking implicit conversions. [Primary source](https://cppreference.com/cpp/language/overload_resolution)
- When an operator operand has class or enumeration type, C++ overload resolution considers both built-in operators and user-defined overloads. [Primary source](https://cppreference.com/cpp/language/overload_resolution)

## Extracted text segment 2

- C++ overload resolution considers every constructor of a class when an object of that class is directly initialized or default-initialized. [Primary source](https://cppreference.com/cpp/language/overload_resolution)
- For list-initialization of a non-aggregate class with an empty initializer list, overload resolution skips the first phase if the class has a default constructor. [Primary source](https://cppreference.com/cpp/language/overload_resolution)

## Extracted text segment 3

- C++ overload resolution selects a function when it outranks every other viable candidate. [Primary source](https://cppreference.com/cpp/language/overload_resolution)
- A standard conversion sequence takes the rank of its lowest-ranked constituent conversion. [Primary source](https://cppreference.com/cpp/language/overload_resolution)

## Extracted text segment 4

- Since C++20, overload resolution for a reference to an array of unknown bound uses the worst implicit conversion needed to convert the initializer list elements to the array element type. [Primary source](https://cppreference.com/cpp/language/overload_resolution)
- For an aggregate parameter that can be initialized from the initializer list by aggregate initialization, the implicit conversion sequence is user-defined and its second standard conversion is an identity conversion. [Primary source](https://cppreference.com/cpp/language/overload_resolution)
