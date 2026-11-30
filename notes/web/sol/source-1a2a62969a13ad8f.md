---
type: document
title: "High Performance and Easy Deployment of vLLM in K8S with “vLLM production-stack” – LMCache Blog"
resource: https://blog.lmcache.ai/en/2025/01/21/high-performance-and-easy-deployment-of-vllm-in-k8s-with-vllm-production-stack/
description: Findings from the retrieved public document.
source_sha256: e791ec8f1b3e0f70358a7374f84934fd6efc10fca0acf25ec216de2ff473d90c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- vLLM Production-stack uses prefix-aware routing to send requests to the vLLM instance that already holds the relevant KV cache. [Primary source](https://blog.lmcache.ai/en/2025/01/21/high-performance-and-easy-deployment-of-vllm-in-k8s-with-vllm-production-stack/)
- In a multi-round Q&A benchmark, the source reports that vLLM Production-stack achieved lower time to first token and lower inter-token latency than vLLM with KServe and a commercial endpoint service. [Primary source](https://blog.lmcache.ai/en/2025/01/21/high-performance-and-easy-deployment-of-vllm-in-k8s-with-vllm-production-stack/)
