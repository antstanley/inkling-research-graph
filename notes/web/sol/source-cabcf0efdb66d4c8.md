---
type: document
title: "Inference Gateway (GAIE)"
resource: https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md
description: Findings from the retrieved public document.
source_sha256: 1ce46a805271d3753c553a64d48c8f868a8557f6e7939dea7aa2bcaa8999e587
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo router runs the model’s tokenizer inline to make KV cache routing decisions based on tokens. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
- The Dynamo Inference Gateway integration supports both aggregated and disaggregated serving. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)

## Extracted text segment 2

- The EPP handles Dynamo router bookkeeping on behalf of the frontend router. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
- Starting with Gateway API Inference Extension v1.2.1, the EPP communicates routing decisions exclusively through HTTP headers forwarded to backend workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/inference-gateway-gaie.md)
