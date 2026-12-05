---
type: document
title: "Model Management — NVIDIA Triton Inference Server"
resource: https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_management.html
description: Findings from the retrieved public document.
source_sha256: fdde60aaa8ff8774147fa6fcd8df5ecc7c1f1122b4b3b3ffc4fa0b0a395b54ec
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In POLL mode, Triton periodically checks the model repository and attempts to load or unload models in response to detected changes. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_management.html)
- Triton reduces service downtime by loading new models in the background while continuing to serve inference requests on existing models. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/model_management.html)
