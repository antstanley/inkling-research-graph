---
type: document
title: "is_discarded - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/is_discarded/
description: Findings from the retrieved public document.
source_sha256: aeba96a90e356d101a892f6c9ac1186ccdb96cc3a4b00c24d3e59428e188d2c7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A JSON parse error yields a discarded value when allow_exceptions is false, and is_discarded() returns true for that value. [Primary source](https://json.nlohmann.me/api/basic_json/is_discarded/)
- The JSON parser returns null when its callback discards the top-level value. [Primary source](https://json.nlohmann.me/api/basic_json/is_discarded/)
