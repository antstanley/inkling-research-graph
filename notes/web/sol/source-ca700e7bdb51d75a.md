---
type: document
title: "flatten - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/flatten/
description: Findings from the retrieved public document.
source_sha256: ceac637bed27230f1212a5db97a3f28be19be33f2f046fda57ea7da3de13a507
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The flatten function returns a JSON object that maps JSON pointers to primitive values. [Primary source](https://json.nlohmann.me/api/basic_json/flatten/)
- The flatten function converts empty objects and arrays to null, and unflatten preserves those null values. [Primary source](https://json.nlohmann.me/api/basic_json/flatten/)
