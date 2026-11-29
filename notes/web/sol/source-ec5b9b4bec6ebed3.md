---
type: document
title: "to_ubjson - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/to_ubjson/
description: Findings from the retrieved public document.
source_sha256: 5d29c9829374431a9fff683a74f213ad036c030c7eac06b8fecd69c051a460bf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The to_ubjson function serializes a JSON value into UBJSON and can return the result as a byte vector. [Primary source](https://json.nlohmann.me/api/basic_json/to_ubjson/)
- UBJSON containers with type annotations need a preceding size so the reader can decode them. [Primary source](https://json.nlohmann.me/api/basic_json/to_ubjson/)
