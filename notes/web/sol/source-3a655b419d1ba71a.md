---
type: document
title: "Frontend"
resource: https://docs.nvidia.com/dynamo/v1.2.0/components/frontend.md
description: Findings from the retrieved public document.
source_sha256: b809d1e6e33d77f0f25bc2723388e293e4d379cb691a92b852c6cb7c1b35dac6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo Frontend serves LLM inference through OpenAI-compatible HTTP and KServe gRPC endpoints. It preprocesses and routes requests and formats responses. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/frontend.md)
- The HTTP frontend automatically discovers backend workers when they register a model. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/frontend.md)
