---
type: document
title: "GitHub - 1261385937/nlohmann_json_reflect: a reflect extension for https://github.com/nlohmann/json · GitHub"
resource: https://github.com/1261385937/nlohmann_json_reflect
description: Findings from the retrieved public document.
source_sha256: 9277d4a487a6f8ce25a1723824d34a58f7110c3ed8d0db7f88e457fb59072f72
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The reflection extension for nlohmann/json supports multiple layers of nesting that combine standard library containers and reflected structs. [Primary source](https://github.com/1261385937/nlohmann_json_reflect)
- When converting JSON to a struct, an absent field leaves its std::optional member empty. When converting a struct to JSON, an empty std::optional becomes null. [Primary source](https://github.com/1261385937/nlohmann_json_reflect)
