---
type: document
title: "crend - JSON for Modern C++ Two rows of sixteen cells. The upper row shows the reversed sequence: rend() points to a dashed position before the first element and rbegin() to the la"
resource: https://json.nlohmann.me/api/basic_json/crend/
description: Findings from the retrieved public document.
source_sha256: ed99200ba1bac422dcfe99cd2bab697531d87b971d318be080c161edbbf1bf4d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The documentation says crend() returns a const reverse iterator positioned before the first element. Dereferencing it results in undefined behavior. [Primary source](https://json.nlohmann.me/api/basic_json/crend/)
- The documentation guarantees that calling crend() never throws an exception. [Primary source](https://json.nlohmann.me/api/basic_json/crend/)
