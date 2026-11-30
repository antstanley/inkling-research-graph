---
type: document
title: "TensorRT-LLM Deployment Templates"
resource: https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/tensor-rt-llm.md
description: Findings from the retrieved public document.
source_sha256: 7419f6ac4cf289c8f1961eaec53dd2eefcb0e9e11a1fe39d9ce8d1327127de9f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The documentation groups TensorRT-LLM deployment manifests by serving topology, including aggregated and disaggregated configurations. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/tensor-rt-llm.md)
- The multinode template distributes disaggregated serving across multiple nodes and bundles a ConfigMap and a PersistentVolumeClaim. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/tensor-rt-llm.md)

## Extracted text segment 2

- The TensorRT-LLM deployment separates prefill and decode into distinct components, each configured for two nodes. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/tensor-rt-llm.md)
- The decode engine configuration sets tensor parallelism to eight and caps the token count at 8,192. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/tensor-rt-llm.md)
