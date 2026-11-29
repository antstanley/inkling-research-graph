---
type: document
title: "Object Order - JSON for Modern C++"
resource: https://json.nlohmann.me/features/object_order/
description: Findings from the retrieved public document.
source_sha256: a15810cf11154d0f8506f3ef077c610daee4da250abbc0ba516899c95ccc6516
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The default nlohmann::json type stores objects in a std::map, which keeps keys in alphabetical order. [Primary source](https://json.nlohmann.me/features/object_order/)
- Parsing directly with nlohmann::ordered_json preserves the order in which object keys appear in the input. [Primary source](https://json.nlohmann.me/features/object_order/)
