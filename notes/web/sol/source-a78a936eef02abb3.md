---
type: document
title: "KV Events for Custom Engines"
resource: https://docs.nvidia.com/dynamo/v1.0.0/integrations/kv-events-for-custom-engines.md
description: Findings from the retrieved public document.
source_sha256: 9fd8c20bd9a2391d69a196696abf419569c2dd680792c358c8512e633ce58ea0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s KV Router uses real-time events from backend workers to track which workers hold each KV cache block. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/integrations/kv-events-for-custom-engines.md)
- Dynamo’s KV event publisher can subscribe to a ZMQ socket and automatically forward an engine’s cache events to the Dynamo event plane. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/integrations/kv-events-for-custom-engines.md)
