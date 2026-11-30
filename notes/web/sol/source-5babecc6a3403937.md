---
type: document
title: "Developing the Operator with Tilt"
resource: https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/developing-with-tilt.md
description: Findings from the retrieved public document.
source_sha256: 75d694ddaf5385dab476cdcc6c6ae90dc406bb5a19ca5928ad0d57574bbe34f2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Tilt watches the Dynamo Kubernetes operator's Go source files, recompiles the binary when they change, and restarts the process after syncing the binary into the running container. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/developing-with-tilt.md)
- At startup, the Dynamo operator's built-in certificate controller creates a self-signed CA and webhook serving certificate, then injects the CA bundle into the validating and mutating webhook configurations. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/developing-with-tilt.md)
