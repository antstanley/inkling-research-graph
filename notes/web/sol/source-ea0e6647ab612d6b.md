---
type: document
title: "Dynamo Event Plane"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/event-plane.md
description: Findings from the retrieved public document.
source_sha256: 09058ebffd2609f5a014b788f5c7e433e17cff60622f1e75b6f627cd251f3969
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s event plane uses publish-subscribe messaging to exchange events between components in near real time. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/event-plane.md)
- Workers publish KV cache state so Dynamo’s router can use it when scheduling requests. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/design-docs/event-plane.md)
