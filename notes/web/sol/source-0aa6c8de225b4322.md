---
type: document
title: "GitHub - nlohmann/json: JSON for Modern C++ · GitHub"
resource: https://github.com/nlohmann/json
description: Findings from the retrieved public document.
source_sha256: f8d7b42c6d7aa705f0d3ba82f7d450aedc75c74f31704dbb1e73bfa1951f3dbc
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The library uses C++ operators to make JSON values feel like native types. [Primary source](https://github.com/nlohmann/json)
- The C++11 library is distributed as a single header, json.hpp. [Primary source](https://github.com/nlohmann/json)
- The parser accepts iterator ranges and interprets 1-, 2-, and 4-byte integer elements as UTF-8, UTF-16, and UTF-32, respectively. [Primary source](https://github.com/nlohmann/json)

## Extracted text segment 2

- SAX callbacks return booleans that control whether JSON parsing continues. [Primary source](https://github.com/nlohmann/json)
- The library converts STL sequence containers with JSON-compatible elements into JSON arrays. [Primary source](https://github.com/nlohmann/json)
- The library supports JSON Patch (RFC 6902) to represent changes between two JSON values. [Primary source](https://github.com/nlohmann/json)

## Extracted text segment 3

- nlohmann/json provides macros that reduce boilerplate when converting C++ structs to and from JSON objects. [Primary source](https://github.com/nlohmann/json)
- The default serializer uses argument-dependent lookup to find conversion functions in the C++ type’s namespace. [Primary source](https://github.com/nlohmann/json)
- The library encodes and decodes JSON values in six binary formats: BSON, CBOR, MessagePack, UBJSON, BJData, and BON8. [Primary source](https://github.com/nlohmann/json)

## Extracted text segment 4

- nlohmann/json provides a single-header option for processing JSON in C++11 projects. [Primary source](https://github.com/nlohmann/json)
- The nlohmann_json::nlohmann_json CMake interface target supplies include directories and C++11 compile requirements. [Primary source](https://github.com/nlohmann/json)
- A CMake project can use the same namespaced target whether it finds an external nlohmann/json package or embeds the library. [Primary source](https://github.com/nlohmann/json)

## Extracted text segment 5

- The JSON library added line and column information to help locate parse errors. [Primary source](https://github.com/nlohmann/json)
- The source reports that using Grisu2 to format floating-point values allowed more round-trip checks to pass. [Primary source](https://github.com/nlohmann/json)
- The library added binary value support across four formats, including MessagePack and UBJSON. [Primary source](https://github.com/nlohmann/json)

## Extracted text segment 6

- The library targets strict JSON conformance with RFC 8259. [Primary source](https://github.com/nlohmann/json)
- CI exercises both versions of JSONTestSuite. The updated suite runs every mandatory acceptance and rejection case through strict parse(). [Primary source](https://github.com/nlohmann/json)
- parse() rejects trailing data. The stream extraction operator reads one JSON value and leaves the stream positioned immediately after it. [Primary source](https://github.com/nlohmann/json)

## Extracted text segment 7

- The library reads JSON files as UTF-8 and also parses UTF-16 and UTF-32 from std::u16string and std::u32string, respectively. [Primary source](https://github.com/nlohmann/json)
- With ignore_comments enabled, the parser treats line and block comments as whitespace. [Primary source](https://github.com/nlohmann/json)
- The maintainers report that their checks with Valgrind and AddressSanitizer found no memory leaks. [Primary source](https://github.com/nlohmann/json)
