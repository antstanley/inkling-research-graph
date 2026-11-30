---
type: document
title: "vLLM Deployment Templates"
resource: https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/v-llm.md
description: Findings from the retrieved public document.
source_sha256: 257d8ada2b313a5e7214f27df6cadfb8934b0aa83854065181717d71a8685a0e
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- NVIDIA Dynamo groups its vLLM deployment templates by serving topology, with examples for aggregated and disaggregated serving. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/v-llm.md)
- The approximate KV-aware router estimates cache state locally from routing decisions and uses time-to-live expiration and pruning. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/v-llm.md)

## Extracted text segment 2

- The tracing example enables OpenTelemetry for a disaggregated vLLM deployment. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/v-llm.md)
- GPU Memory Service failover keeps one engine pod primary and the remaining engine pods as hot shadows. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/v-llm.md)
