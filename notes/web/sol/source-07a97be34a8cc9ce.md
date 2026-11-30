---
type: document
title: "Dynamo Event Plane"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/event-plane.md
description: Findings from the retrieved public document.
source_sha256: 1bd862d5fc46fd64d3fa37356ef49cba1bd1d0b52e3ab3643376501caee85d2d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's event plane uses publish-subscribe messaging to exchange events between components in near real time. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/event-plane.md)
- With the ZMQ transport, subscribers discover and connect to active publishers automatically. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/design-docs/event-plane.md)
