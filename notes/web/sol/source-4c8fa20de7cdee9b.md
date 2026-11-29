---
type: document
title: "Runtime Assertions - JSON for Modern C++"
resource: https://json.nlohmann.me/features/assertions/
description: Findings from the retrieved public document.
source_sha256: e6689c604ae552698dcb0b4a094d59d1ac7bbe28689e8ac75c45ef06f604da6d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The JSON library uses debug assertions to check class invariants and detect undefined behavior. [Primary source](https://json.nlohmann.me/features/assertions/)
- The documentation says that starting in version 3.12.0, parsing from a null FILE or char pointer throws parse_error.101. [Primary source](https://json.nlohmann.me/features/assertions/)
