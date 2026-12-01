---
type: document
title: "KV Events for Custom Engines"
resource: https://docs.nvidia.com/dynamo/v1.1.0/integrations/kv-events-for-custom-engines.md
description: Findings from the retrieved public document.
source_sha256: def53e01cc0dcc6526abc4aff73a38beee5921263e8fde6ada3f3c5bc31708d9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s KV Router uses real-time events from backend workers to track which KV cache blocks each worker holds. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/integrations/kv-events-for-custom-engines.md)
- Dynamo uses cumulative block hashes that cover the sequence through the current block, enabling prefix matching across requests. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/integrations/kv-events-for-custom-engines.md)
