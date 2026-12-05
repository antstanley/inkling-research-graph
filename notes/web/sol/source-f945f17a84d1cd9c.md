---
type: document
title: "to_bon8 - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/to_bon8/
description: Findings from the retrieved public document.
source_sha256: 45ad40b362d18aa19b3227f62f2a7ba3230f82f1debe0e967a0bf4768d214ea4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- BON8 encodes strings in UTF-8 without a length prefix. [Primary source](https://json.nlohmann.me/api/basic_json/to_bon8/)
- The documentation states that serialization time grows linearly with the size of the JSON value. [Primary source](https://json.nlohmann.me/api/basic_json/to_bon8/)
