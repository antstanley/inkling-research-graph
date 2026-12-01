---
type: document
title: "LMCache"
resource: https://docs.nvidia.com/dynamo/v1.1.1/integrations/lm-cache.md
description: Findings from the retrieved public document.
source_sha256: 4a562ee7b7e2968aefc1a9b5bff5aa7045b22c1d62ca115f530f71b386c7cb78
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LMCache stores key-value caches for reusable text segments so serving instances can skip prefill when those segments recur anywhere in a prompt. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/integrations/lm-cache.md)
- In Dynamo’s documented disaggregated setup, the prefill worker uses LMCache to offload the key-value cache and NIXL to transfer it to the decode worker. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/integrations/lm-cache.md)
