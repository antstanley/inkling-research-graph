---
type: document
title: "operator<= - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/operator_le/
description: Findings from the retrieved public document.
source_sha256: 78fd56ad883319fd496a7233ea770d52e959b6f23e4d09451c9377a65358930f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The less-than-or-equal operator converts a scalar operand to JSON before comparing the two values. [Primary source](https://json.nlohmann.me/api/basic_json/operator_le/)
- Since C++20, an array or object comparison is unordered if it encounters a NaN paired with a number or another NaN before any other difference. [Primary source](https://json.nlohmann.me/api/basic_json/operator_le/)
