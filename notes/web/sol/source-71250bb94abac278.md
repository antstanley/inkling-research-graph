---
type: document
title: "LMCache Integration in Dynamo"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/lm-cache-integration.md
description: Findings from the retrieved public document.
source_sha256: 810d0bbd35a35512a36510017782d0c63019909afcf838c3e9e55ea1c83af37d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LMCache lets Dynamo’s vLLM backend reuse stored KV caches for recurring text across serving instances, including text outside the prompt prefix. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/lm-cache-integration.md)
- In Dynamo’s disaggregated serving mode, dedicated workers handle prompt prefill and token decoding separately. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/lm-cache-integration.md)
