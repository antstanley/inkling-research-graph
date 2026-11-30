---
type: document
title: "Deploy LMCache MP"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/kv-cache-offloading/deploy-lm-cache-mp.md
description: Findings from the retrieved public document.
source_sha256: 6f4a468601e0bb758257b23f4a74e0679a3274c67ef01ed3bc184305c7cec702
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The guide deploys aggregated vLLM serving with Dynamo on Kubernetes and offloads the KV cache to a per-node LMCache MP DaemonSet. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-cache-offloading/deploy-lm-cache-mp.md)
- LMCache MP uses CUDA interprocess communication across Kubernetes Pods to share tensors with the vLLM worker. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/kv-cache-offloading/deploy-lm-cache-mp.md)
