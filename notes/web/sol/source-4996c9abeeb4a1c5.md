---
type: document
title: "Inference Gateway (GAIE)"
resource: https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md
description: Findings from the retrieved public document.
source_sha256: c53c665af43cf09befa8796729724bd991db79664d63135d44c27dcde9eab887
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's Inference Gateway plugin runs the model's tokenizer inline to make KV cache routing token-aware. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
- Dynamo's Inference Gateway integration supports both aggregated and disaggregated serving. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)

## Extracted text segment 2

- The EPP handles Dynamo router bookkeeping, removing the need for the frontend router to synchronize its state. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
- Starting with version 1.2.1, the EPP communicates routing decisions exclusively through HTTP headers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
