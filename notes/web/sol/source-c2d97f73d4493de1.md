---
type: document
title: "KV Events for Custom Engines"
resource: https://docs.nvidia.com/dynamo/v1.0.2/integrations/kv-events-for-custom-engines.md
description: Findings from the retrieved public document.
source_sha256: b46b61e3e055327619b8a12e6fe3973099673e881184f88c8a00963f8871c311
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s KV Router uses real-time events from backend workers to track which KV cache blocks each worker holds. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/integrations/kv-events-for-custom-engines.md)
- In relay mode, KvEventPublisher subscribes to an engine’s ZMQ endpoint and automatically forwards KV events to the Dynamo event plane. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/integrations/kv-events-for-custom-engines.md)
