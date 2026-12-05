---
type: document
title: "5.2. CUDA Environment Variables — CUDA Programming Guide"
resource: https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/environment-variables.html
description: Findings from the retrieved public document.
source_sha256: 429234350b70d813f75d68ef5ab1ff71cc24c47a5acad0cd7751ed602a7e3a50
reading_scope: Extracted publisher prose
---

- CUDA_VISIBLE_DEVICES controls which GPUs an application sees and their enumeration order. An unset value exposes all GPUs, while an empty value hides them all. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/environment-variables.html)
- CUDA_CACHE_DISABLE turns off JIT caching. The documentation reports that this increases initial load time and forces PTX recompilation on each run unless the binary already contains CUBIN for the running architecture. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/environment-variables.html)
- CUDA_DEVICE_MAX_COPY_CONNECTIONS sets the number of copy work queues on devices with compute capability 8.0 or higher. It overrides the copy queue count from CUDA_DEVICE_MAX_CONNECTIONS when both variables are set. [Primary source](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/environment-variables.html)
