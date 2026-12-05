---
type: document
title: "insert - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/insert/
description: Findings from the retrieved public document.
source_sha256: 4339cabc1017c3b15afffda1cf28ff0932a69f4793ea80fd22d69a4c786128ea
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The single-value insert overload places the new element immediately before the position indicated by the iterator. [Primary source](https://json.nlohmann.me/api/basic_json/insert/)
- If inserting into a JSON array causes reallocation, every iterator becomes invalid, including the end iterator. [Primary source](https://json.nlohmann.me/api/basic_json/insert/)
