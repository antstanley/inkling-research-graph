---
type: document
title: "KV Event Publishing for Custom Engines"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/integrations/kv-events-for-custom-engines.md
description: Findings from the retrieved public document.
source_sha256: 91e84f6a8e5a4ae0ccbd6514af2e34cc6760a4bb94822e78b7cc26b935abcb88
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s KV Router uses real-time events from backend workers to track which cache blocks each worker holds. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/integrations/kv-events-for-custom-engines.md)
- Custom inference engines can publish KV cache events directly to NATS or use a Dynamo subscriber to forward events from ZMQ to NATS. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/integrations/kv-events-for-custom-engines.md)
