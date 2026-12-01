---
type: document
title: "Inference Gateway (GAIE)"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md
description: Findings from the retrieved public document.
source_sha256: 77061ca80d29ed0fb44f12bab21b8cacee0d296da1027afb29897fdb194bcffa
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's gateway plugin runs the model's tokenizer inline to make KV cache routing token-aware. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
- The Endpoint Picker uses live KV cache events from workers to route requests to the worker with the greatest prefix cache overlap. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)

## Extracted text segment 2

- If a selected worker exceeds the configured load threshold, the router selects the next best candidate. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
- The Inference Gateway exposes HTTP endpoints for submitting model inference requests. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
