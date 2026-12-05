---
type: document
title: "ordered_json - JSON for Modern C++"
resource: https://json.nlohmann.me/api/ordered_json/
description: Findings from the retrieved public document.
source_sha256: c11e21687bddcac974c92c688f03ea4ca889ab8164dc4d126f1fda45661de8e5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The ordered_json type keeps object keys in the order they were inserted. [Primary source](https://json.nlohmann.me/api/ordered_json/)
- Adding object elements can trigger a reallocation that invalidates all iterators and references to elements. [Primary source](https://json.nlohmann.me/api/ordered_json/)
