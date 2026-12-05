---
type: document
title: "Bug: JSON Schema Not Respected ? · Issue #7703 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/issues/7703
description: Findings from the retrieved public document.
source_sha256: 609abc07a41c95f69daa72f070ab533ce79bb1be00176271669a2a933bcc72ac
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The first action in the reported llama.cpp output omitted the action field required by the JSON schema. [Primary source](https://github.com/ggml-org/llama.cpp/issues/7703)
- The server log reports a generation rate of 10.36 tokens per second for the example request. [Primary source](https://github.com/ggml-org/llama.cpp/issues/7703)

## Extracted text segment 2

- When an action item schema combined oneOf with shared properties, llama.cpp converted the oneOf alternatives and skipped the top-level action property. [Primary source](https://github.com/ggml-org/llama.cpp/issues/7703)
- The report says the generated grammar accepted output that a JSON Schema validator rejected because an action item lacked the required action field. [Primary source](https://github.com/ggml-org/llama.cpp/issues/7703)
