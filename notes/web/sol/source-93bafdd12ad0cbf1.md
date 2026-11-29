---
type: document
title: "type_name - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/type_name/
description: Findings from the retrieved public document.
source_sha256: bc101b0077987b3f8a81dead9e40650ca4b688ccb5a842cc7377a574dbd9a70c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The type_name function returns a string that error messages can use to identify the JSON value's type. [Primary source](https://json.nlohmann.me/api/basic_json/type_name/)
- The function can return the string "invalid" for a corrupted JSON value when its type enum falls outside the valid range. [Primary source](https://json.nlohmann.me/api/basic_json/type_name/)
