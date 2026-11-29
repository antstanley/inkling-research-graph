---
type: document
title: "emplace - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/emplace/
description: Findings from the retrieved public document.
source_sha256: e141f1a39d830f957e4b2bbf96b84e160afc5598cd606cd1e909725d4d463a36
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Calling emplace on a JSON null value creates an empty object before inserting the new element. [Primary source](https://json.nlohmann.me/api/basic_json/emplace/)
- If adding a value to an ordered_json object triggers reallocation, all iterators and element references are invalidated. [Primary source](https://json.nlohmann.me/api/basic_json/emplace/)
