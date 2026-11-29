---
type: document
title: "Horribly inconsistent behavior between const/non-const reference in operator [] () · Issue #289 · nlohmann/json · GitHub"
resource: https://github.com/nlohmann/json/issues/289
description: Findings from the retrieved public document.
source_sha256: a53aecbdd7495633be25f1b16c1928f43112ce9fb90bf8cc44c2f5345a41e027
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- In the nlohmann/json implementation discussed, indexing a mutable JSON object by a missing key inserts a null value and returns a reference to it. [Primary source](https://github.com/nlohmann/json/issues/289)
- The library offers checked access through at. Indexing a const JSON object by a missing key has undefined behavior. [Primary source](https://github.com/nlohmann/json/issues/289)

## Extracted text segment 2

- The discussion proposes that const JSON subscript access throw when a lookup fails. [Primary source](https://github.com/nlohmann/json/issues/289)
- The proposed child function would return a const reference to an existing child or to a fallback instance if the child is missing. [Primary source](https://github.com/nlohmann/json/issues/289)
