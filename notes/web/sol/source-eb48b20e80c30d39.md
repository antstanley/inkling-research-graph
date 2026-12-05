---
type: document
title: "Inference Gateway (GAIE)"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md
description: Findings from the retrieved public document.
source_sha256: 2244be6151ea70bd9f99833b46ebccbc45fb49e15558e7622644b8fb97f883c2
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's Endpoint Picker uses live KV cache events from workers to route requests to the worker with the greatest prefix cache overlap. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
- Dynamo's Inference Gateway uses disaggregated routing only when the Endpoint Picker configuration defines a prefill profile and prefill workers are available. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)

## Extracted text segment 2

- When the selected worker exceeds the configured load threshold, the Dynamo router selects the next best candidate. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
- The EPP plugins insert precomputed token IDs into the request body so the frontend sidecar can reuse them. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
