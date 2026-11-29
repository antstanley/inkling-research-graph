---
type: document
title: "patch_inplace - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/patch_inplace/
description: Findings from the retrieved public document.
source_sha256: 9277b6383c665f8ae700fdd25c46972d3455c6722efdd387357b6bcabdc24885
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The patch_inplace function modifies the current JSON value directly and returns void. [Primary source](https://json.nlohmann.me/api/basic_json/patch_inplace/)
- If a patch operation fails, earlier operations remain applied to the JSON value. [Primary source](https://json.nlohmann.me/api/basic_json/patch_inplace/)
