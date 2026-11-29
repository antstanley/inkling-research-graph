---
type: document
title: "parse - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/parse/
description: Findings from the retrieved public document.
source_sha256: 04c4d471d39a52a0ef4b7ac4727a687a263c8ced2538de392844a2d0183be97a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The JSON parser accepts a pair of character iterators as input. [Primary source](https://json.nlohmann.me/api/basic_json/parse/)
- An optional callback can filter out unwanted values during JSON deserialization. [Primary source](https://json.nlohmann.me/api/basic_json/parse/)

## Extracted text segment 2

- The source demonstrates that enabling ignore_trailing_commas lets the parser accept a trailing comma after the final element of a JSON array. [Primary source](https://json.nlohmann.me/api/basic_json/parse/)
- The JSON parser infers the input encoding from its character type, interpreting std::u16string as UTF-16 and std::u32string as UTF-32. [Primary source](https://json.nlohmann.me/api/basic_json/parse/)
