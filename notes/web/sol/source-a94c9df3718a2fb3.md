---
type: document
title: "push_back - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/push_back/
description: Findings from the retrieved public document.
source_sha256: bb21e049a5a49bfabd652c7d668ac77c43c8a04a8779f959c6532dc169974709
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Appending an element to a null JSON value with the array overload of push_back first creates an empty array. [Primary source](https://json.nlohmann.me/api/basic_json/push_back/)
- If appending to a JSON array triggers reallocation, all iterators and references to its elements become invalid. [Primary source](https://json.nlohmann.me/api/basic_json/push_back/)
