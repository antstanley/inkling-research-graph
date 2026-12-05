---
type: document
title: "operator T() considered harmful · Issue #958 · nlohmann/json · GitHub"
resource: https://github.com/nlohmann/json/issues/958
description: Findings from the retrieved public document.
source_sha256: 43476a73f14ff23d5de5e243c6dcdd4032f9eb5a3ce550186fa452024e73e986
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The issue reports that assigning a JSON value to an existing object can produce an ambiguous overload error when the destination type defines its own assignment operator. [Primary source](https://github.com/nlohmann/json/issues/958)
- The proposal calls for adding a deprecation warning to the implicit JSON conversion operator before removing it in a future major release. [Primary source](https://github.com/nlohmann/json/issues/958)
