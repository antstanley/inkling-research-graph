---
type: document
title: "Frontend Guide"
resource: https://docs.nvidia.com/dynamo/v1.1.1/components/frontend/frontend-guide.md
description: Findings from the retrieved public document.
source_sha256: 5c762ae2c06e61dd1f7a58ba8c603596e8d43f794ba13e0cff6d82f34e3eb20a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's KServe gRPC frontend supports ModelStreamInfer, a Triton extension that carries multiple inference requests and responses over one bidirectional gRPC stream. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/frontend/frontend-guide.md)
- Dynamo's gRPC server lets operators tune HTTP/2 flow control separately for the connection and for individual streams using environment variables. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/frontend/frontend-guide.md)
