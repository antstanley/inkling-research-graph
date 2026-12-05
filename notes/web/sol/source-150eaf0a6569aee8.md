---
type: document
title: "Bug: JSON Schema - enum behind a $ref generates an object with unrestricted properties · Issue #8073 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/issues/8073
description: Findings from the retrieved public document.
source_sha256: acb2a9b41c91b9efbe0fffa134f7cb42fae384df58395ec34c5f50fdaa3557b4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The reporter observed that llama-server returned the expected dialogue structure when the character and emote enums were defined inline. [Primary source](https://github.com/ggml-org/llama.cpp/issues/8073)
- The reporter observed that referencing separate local enum definitions led llama-server to generate an object with arbitrary properties where an enum value was expected. [Primary source](https://github.com/ggml-org/llama.cpp/issues/8073)

## Extracted text segment 2

- A commenter suspected that the unexpected fallback behavior originated in the C++ JSON Schema-to-grammar converter. [Primary source](https://github.com/ggml-org/llama.cpp/issues/8073)
- A user reported that llama-server build 7045 returned HTTP 500 when JSON Schema conversion failed to resolve a reference in an MCP structured input. [Primary source](https://github.com/ggml-org/llama.cpp/issues/8073)
