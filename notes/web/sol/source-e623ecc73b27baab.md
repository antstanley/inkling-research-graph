---
type: document
title: "Not working for classes containing \"_declspec(dllimport)\" in their declaration · Issue #1108 · nlohmann/json · GitHub"
resource: https://github.com/nlohmann/json/issues/1108
description: Findings from the retrieved public document.
source_sha256: e4ddd340ae015cb44f14e576d2cc3a2dcfdd99827149065439662d87e3f677e9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The reporter traced the serialization failure to a missing include for the header that defined the to_json overloads. [Primary source](https://github.com/nlohmann/json/issues/1108)
- A maintainer explained that when a type belongs to a namespace, its to_json overload needs to be in that same namespace. [Primary source](https://github.com/nlohmann/json/issues/1108)
