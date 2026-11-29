---
type: document
title: "NLOHMANN_DEFINE_TYPE_NON_INTRUSIVE, NLOHMANN_DEFINE_TYPE_NON_INTRUSIVE_WITH_DEFAULT, NLOHMANN_DEFINE_TYPE_NON_INTRUSIVE_ONLY_SERIALIZE - JSON for Modern C++"
resource: https://json.nlohmann.me/api/macros/nlohmann_define_type_non_intrusive/
description: Findings from the retrieved public document.
source_sha256: 389fa5240d1711b94d2da3890ad54035e0e66da5159b1239fff3d07dbd24f9c4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The non-intrusive macros use C++ member variable names as keys in the serialized JSON object. [Primary source](https://json.nlohmann.me/api/macros/nlohmann_define_type_non_intrusive/)
- When a JSON key is missing, the WITH_DEFAULT variant takes the corresponding member value from a default-constructed instance. [Primary source](https://json.nlohmann.me/api/macros/nlohmann_define_type_non_intrusive/)
