---
type: document
title: "operator<<(basic_json), operator<<(json_pointer) - JSON for Modern C++"
resource: https://json.nlohmann.me/api/operator_ltlt/
description: Findings from the retrieved public document.
source_sha256: d36631406ecdfef5500b30268f15d385174420f3defa2aaea7152c45a1dfb9fb
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Streaming a JSON value serializes it through the dump member function. [Primary source](https://json.nlohmann.me/api/operator_ltlt/)
- The output stream's fill setting controls the character used to indent serialized JSON. [Primary source](https://json.nlohmann.me/api/operator_ltlt/)
