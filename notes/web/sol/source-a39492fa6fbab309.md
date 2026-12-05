---
type: document
title: "Event Plane"
resource: https://docs.nvidia.com/dynamo/v1.0.0/design-docs/communication-planes/event-plane.md
description: Findings from the retrieved public document.
source_sha256: 4697dd33f09e7b6cf3d94ae27e2e392bfd0298dbd7164795aef4e5eb901cc3ff
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's event plane uses publish-subscribe messaging to exchange events between components in near real time. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/communication-planes/event-plane.md)
- With the ZMQ transport, workers advertise their publisher addresses through discovery, and subscribers automatically connect to active publishers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/design-docs/communication-planes/event-plane.md)
