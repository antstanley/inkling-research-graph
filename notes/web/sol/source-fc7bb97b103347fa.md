---
type: document
title: "LMCache Integration in Dynamo"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/lm-cache-integration.md
description: Findings from the retrieved public document.
source_sha256: fe5fed0f11eae0801c6110e9f7f3e94cfa98f20a6474ffcfda477661861b33ac
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LMCache stores key-value caches for reusable text so serving instances can reuse prior prefill work across requests, including for text outside the prompt prefix. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/lm-cache-integration.md)
- Dynamo's disaggregated serving mode assigns prompt processing and token generation to separate workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/kvbm/lm-cache-integration.md)
