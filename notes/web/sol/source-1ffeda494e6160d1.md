---
type: document
title: "Prioritize Requests"
resource: https://docs.nvidia.com/dynamo/dev/agents/prioritize-requests.md
description: Findings from the retrieved public document.
source_sha256: e58f9884dc8c3648e1426c9adf23fcf62168cc43fb30070a19b3f9b1773babd5
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When all eligible workers are busy, Dynamo's priority-aware router queues requests and releases them in priority order. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/prioritize-requests.md)
- Dynamo's reply-length classifier uses prompt length and earlier replies from the same session to predict output length and assign higher priority to requests expected to produce shorter replies. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/prioritize-requests.md)

## Extracted text segment 2

- Dynamo uses session IDs to identify sessions for tracing and optional policies. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/prioritize-requests.md)
- Dynamo supports TensorRT-LLM engine priority scheduling starting in version 1.8.0. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/prioritize-requests.md)
