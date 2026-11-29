---
type: document
title: "NLOHMANN_DEFINE_TYPE_INTRUSIVE, NLOHMANN_DEFINE_TYPE_INTRUSIVE_WITH_DEFAULT, NLOHMANN_DEFINE_TYPE_INTRUSIVE_ONLY_SERIALIZE - JSON for Modern C++"
resource: https://json.nlohmann.me/api/macros/nlohmann_define_type_intrusive/
description: Findings from the retrieved public document.
source_sha256: 781e48b6a77a4a9753e1c7631679f46ec35a0b431370661e87c15d7586d23fce
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The intrusive macros use C++ member names as keys in the serialized JSON object. [Primary source](https://json.nlohmann.me/api/macros/nlohmann_define_type_intrusive/)
- The WITH_DEFAULT variant fills in missing JSON keys with member values from a default-constructed object. [Primary source](https://json.nlohmann.me/api/macros/nlohmann_define_type_intrusive/)
