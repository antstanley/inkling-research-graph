---
type: document
title: "LMCache"
resource: https://docs.nvidia.com/dynamo/v1.0.2/integrations/lm-cache.md
description: Findings from the retrieved public document.
source_sha256: f210a6cba2aa281bcb964632e2420d9f96283c2c7bc0b254906bf4477ecb6f3b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LMCache stores KV caches so serving instances can reuse prefill results for repeated text, including text beyond a shared prefix. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/integrations/lm-cache.md)
- In Dynamo's disaggregated serving mode, the prefill worker uses LMCache to offload KV caches and NIXL to transfer them to the decode worker. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/integrations/lm-cache.md)
