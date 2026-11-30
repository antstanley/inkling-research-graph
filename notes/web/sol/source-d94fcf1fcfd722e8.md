---
type: document
title: "LMCache Integration in Dynamo"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/components/kvbm/lm-cache-integration.md
description: Findings from the retrieved public document.
source_sha256: 587cc639a5839d67303b772a60815c16cf3fb1cbb73dde6a82fa3750864b4b01
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LMCache stores key-value caches from prefill so serving instances can reuse them when the same text recurs, including outside a prompt prefix. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/kvbm/lm-cache-integration.md)
- In Dynamo's disaggregated vLLM deployment, the prefill worker uses LMCache to offload key-value cache data and NIXL to transfer it to the decode worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/kvbm/lm-cache-integration.md)
