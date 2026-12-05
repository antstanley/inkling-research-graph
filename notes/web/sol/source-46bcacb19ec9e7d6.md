---
type: document
title: "Fault Tolerance Overview"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/overview.md
description: Findings from the retrieved public document.
source_sha256: f284f853040c79d21d651370480d33e9a777302d083932d319ff132a0440e2f9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo can recover an in-flight generation after a worker fails by moving the request to a healthy worker. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/overview.md)
- Dynamo runs active and standby engines on the same node so the standby can take over locally after an engine failure. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/fault-tolerance/overview.md)
