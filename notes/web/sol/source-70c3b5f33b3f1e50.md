---
type: document
title: "VLM Performance Optimization | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization
description: Findings from the retrieved public document.
source_sha256: c23881b4e6473903901f90356b7e9c0a00e59f37156133cec8d39bb1cb729215
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s multimodal KV routing directs repeat requests to the worker that already holds their KV cache. [Primary source](https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization)
- Dynamo’s embedding cache lets the vision encoder skip media it has already encoded, including images and video clips. [Primary source](https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization)
