---
type: document
title: "Batchers — NVIDIA Triton Inference Server"
resource: https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/batcher.html
description: Findings from the retrieved public document.
source_sha256: 7f67605c3ed0157f03a13ae8625d32cc0fc1d84625fcdc35e81ba6d7f093ca47
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Triton groups inference requests for stateless models into batches at runtime. The documentation says this typically increases throughput. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/batcher.html)
- Triton’s sequence batcher routes all inference requests in a stateful sequence to the same model instance. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/batcher.html)
