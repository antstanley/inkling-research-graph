---
type: document
title: "Arbitrary Type Conversions - JSON for Modern C++"
resource: https://json.nlohmann.me/features/arbitrary_types/
description: Findings from the retrieved public document.
source_sha256: 706e9639f297b4f4dd5f3de280ec4260203252f6077b25692e3054d4f5c4099f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The nlohmann JSON constructor automatically calls a custom type's to_json function when converting a value of that type. [Primary source](https://json.nlohmann.me/features/arbitrary_types/)
- The documentation gives a limit of 63 member variables for the standard conversion macros. [Primary source](https://json.nlohmann.me/features/arbitrary_types/)

## Extracted text segment 2

- The default nlohmann JSON serializer uses argument-dependent lookup to find free conversion functions for a C++ type. [Primary source](https://json.nlohmann.me/features/arbitrary_types/)
- A value-returning from_json overload lets get() deserialize ordinary C++ value types that lack a default constructor. [Primary source](https://json.nlohmann.me/features/arbitrary_types/)
