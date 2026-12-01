---
type: document
title: "Event Plane"
resource: https://docs.nvidia.com/dynamo/v1.1.1/design-docs/communication-planes/event-plane.md
description: Findings from the retrieved public document.
source_sha256: 709c49fb50fa35cfeebc03be153c0890f9510d6f93058a51b63d8221dc79c604
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s event plane uses publish-subscribe messaging to exchange KV cache updates, worker load metrics, and sequence tracking events between components. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/communication-planes/event-plane.md)
- With ZMQ, workers advertise their publisher addresses through the discovery system, and subscribers automatically connect to active publishers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/communication-planes/event-plane.md)
