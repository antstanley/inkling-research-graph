---
type: document
title: "TensorRT Ecosystem — NVIDIA TensorRT"
resource: https://docs.nvidia.com/deeplearning/tensorrt/latest/architecture/architecture-overview.html
description: Findings from the retrieved public document.
source_sha256: 5ec8ea59a855f7905566a00f6808750f8991ef2439bdd5686de501e1db570050
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- On NVIDIA GPUs using Ampere or later architectures, MIG divides one physical GPU into smaller instances with dedicated compute and memory. [Primary source](https://docs.nvidia.com/deeplearning/tensorrt/latest/architecture/architecture-overview.html)
- TensorRT multi-device inference splits one network across GPUs. Each GPU runs its own engine instance and uses collective operations to exchange intermediate tensors. [Primary source](https://docs.nvidia.com/deeplearning/tensorrt/latest/architecture/architecture-overview.html)
