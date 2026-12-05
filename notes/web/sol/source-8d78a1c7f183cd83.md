---
type: document
title: "Performance - JSON for Modern C++ Size of canada.json in each binary format relative to minified J​SON canada.json, B​JData: 53.2 % of minified J​SON canada.json, B​ON8: 50.5 % of "
resource: https://json.nlohmann.me/features/performance/
description: Findings from the retrieved public document.
source_sha256: 2525403c403a62308ea8faf80d492acb5cbe338c6e05ec0a8c26e9dac5e5eae9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The parser emits SAX events internally, and the standard parse function uses those events to build a complete JSON value tree in memory. [Primary source](https://json.nlohmann.me/features/performance/)
- The source reports that CBOR and MessagePack each used 50.5% of the minified JSON size for a numeric-array-heavy document and about 87–88% for a string-heavy document. [Primary source](https://json.nlohmann.me/features/performance/)

## Extracted text segment 2

- When enabled, JSON_DIAGNOSTICS adds a JSON Pointer to exception messages to identify the value that triggered the error. [Primary source](https://json.nlohmann.me/features/performance/)
- JSON_DIAGNOSTIC_POSITIONS exposes the start and end byte offsets of a value in the parsed input. [Primary source](https://json.nlohmann.me/features/performance/)
