---
type: document
title: "(Constructor) - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/basic_json/
description: Findings from the retrieved public document.
source_sha256: 5d056c543f074e73a5cc856a9f495afbeaddf37b7f2d9ca0529178d07d02c0c0
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- With default type deduction, an empty initializer list creates an empty JSON object. [Primary source](https://json.nlohmann.me/api/basic_json/basic_json/)
- The basic_json move constructor transfers resources from the source and leaves it as JSON null. [Primary source](https://json.nlohmann.me/api/basic_json/basic_json/)

## Extracted text segment 2

- The documentation states that constructing a JSON value from an iterator range takes time linear in the distance between the two iterators. [Primary source](https://json.nlohmann.me/api/basic_json/basic_json/)
- The example shows that converting ordered_json to json and back leaves the object keys in sorted order. [Primary source](https://json.nlohmann.me/api/basic_json/basic_json/)

## Extracted text segment 3

- The nlohmann JSON array constructor accepts a count and a value, then fills the array with that many copies of the value. [Primary source](https://json.nlohmann.me/api/basic_json/basic_json/)
- The nlohmann JSON library can construct a JSON container from a range specified by two iterators. [Primary source](https://json.nlohmann.me/api/basic_json/basic_json/)
