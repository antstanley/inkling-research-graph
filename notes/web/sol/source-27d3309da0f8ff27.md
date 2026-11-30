---
type: document
title: "Request Plane"
resource: https://docs.nvidia.com/dynamo/v1.0.2/design-docs/communication-planes/request-plane.md
description: Findings from the retrieved public document.
source_sha256: 46759267a1b663883a4a7efd7f9c7999162d5798c2dbb86417ad3ff66886a45b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses TCP by default for direct communication between services. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/communication-planes/request-plane.md)
- Dynamo uses a common client and server interface across request transports, so applications can switch transports without code changes. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/communication-planes/request-plane.md)
