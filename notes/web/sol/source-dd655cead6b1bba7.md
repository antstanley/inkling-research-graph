---
type: document
title: "value - JSON for Modern C++"
resource: https://json.nlohmann.me/api/basic_json/value/
description: Findings from the retrieved public document.
source_sha256: c95e2c54181c6aefc4bf80d2f377a2a1d4f0b24e0691965ba646e0ed2e4efd1e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The JSON value function returns a copy of the stored element when the key exists and the supplied default when the key is missing. [Primary source](https://json.nlohmann.me/api/basic_json/value/)
- The supplied default value’s type determines the JSON value function’s return type unless the caller explicitly specifies a return type. [Primary source](https://json.nlohmann.me/api/basic_json/value/)
