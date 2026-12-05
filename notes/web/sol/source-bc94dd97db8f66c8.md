---
type: document
title: "Zero-copy JSON views - JSON for Modern C++ The same J​SON text parsed by basic_json::parse() and by json_document::parse()"
resource: https://json.nlohmann.me/features/json_view/
description: Findings from the retrieved public document.
source_sha256: 7c53722f3d5e9d0fd002b4fccd8d8e6d15b4b5a1b4e01a7b15ddbd391d863a0f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The source describes a JSON parser that builds a flat index with one 16-byte entry per value and per object key, in document order. [Primary source](https://json.nlohmann.me/features/json_view/)
- A JSON view can materialize a selected subtree into a basic_json value, so callers can build just the value they need. [Primary source](https://json.nlohmann.me/features/json_view/)
