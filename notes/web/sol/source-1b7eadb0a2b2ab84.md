---
type: document
title: "LMCache Integration in Dynamo"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/integrations/lm-cache.md
description: Findings from the retrieved public document.
source_sha256: 7dcf390bc1c4226fbfb29308c741f45749dc38da1a13d19e4188118fdb386c15
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LMCache stores key-value caches so serving instances can reuse prefill results for repeated text, including text outside the prompt prefix. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/integrations/lm-cache.md)
- In disaggregated serving, Dynamo assigns prompt prefill and token decoding to separate workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/integrations/lm-cache.md)
