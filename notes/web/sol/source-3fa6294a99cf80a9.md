---
type: document
title: "Using fifo_map · Issue #485 · nlohmann/json · GitHub"
resource: https://github.com/nlohmann/json/issues/485
description: Findings from the retrieved public document.
source_sha256: 9d55e52f3f28d0b2f228512a295de51a4be1ac13980f8174e7abfc1abfdbc98f
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The documentation cited in the thread lists tsl::ordered_map and nlohmann::fifo_map as examples of containers for specializing the JSON object type. [Primary source](https://github.com/nlohmann/json/issues/485)
- The Clang diagnostic shows that the fifo_map constructor tries to initialize a std::less comparator with a pointer to its internal key map, which causes compilation to fail. [Primary source](https://github.com/nlohmann/json/issues/485)

## Extracted text segment 2

- The fifo_map comparator needs access to stored keys. [Primary source](https://github.com/nlohmann/json/issues/485)
- A participant used fifo_map to try to preserve JSON object keys in insertion order. [Primary source](https://github.com/nlohmann/json/issues/485)

## Extracted text segment 3

- The example writes the diagnostic field to JSON only when the optional value is present. [Primary source](https://github.com/nlohmann/json/issues/485)
- The questioner reported that using the namespace-qualified my_json alias in main.cpp resolved the conversion error. [Primary source](https://github.com/nlohmann/json/issues/485)
