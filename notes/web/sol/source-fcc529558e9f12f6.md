---
type: document
title: "TensorRT-LLM/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md at main · NVIDIA/TensorRT-LLM · GitHub"
resource: https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md
description: Findings from the retrieved public document.
source_sha256: e2107ea98f233d53a5505c9715299ebf45510089e1f8f8af86abb556b8254f31
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The source reports a roughly 53× denoising speedup and a 41× end-to-end speedup for Wan 2.2 T2V-A14B when scaling from one NVIDIA B200 to a full GB200 NVL72 rack. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md)
- Ulysses switches from sequence sharding to attention-head sharding for the attention operation, giving each GPU the full sequence for its assigned heads. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md)

## Extracted text segment 2

- Async Ulysses uses a separate CUDA stream to overlap value transfers with query projection and query transfers with key projection. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md)
- In the isolated B200 benchmark at Ulysses size 8, the source reports 194 µs for Async Ulysses versus 251 µs for fused QKV all-to-all. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md)

## Extracted text segment 3

- Parallel VAE decode splits the latent tensor along height or width. Each rank decodes its spatial slice locally, and a final all-gather reconstructs the video. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md)
- On the 72-GPU NVL72 benchmark, the source reports that moving VAE decode from one rank to eight reduced decode latency from 2.72 to 0.83 seconds and end-to-end latency from 11.08 to 9.20 seconds. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md)

## Extracted text segment 4

- The source reports that all tested parallel configurations matched the single-GPU reference within an absolute tolerance of 0.01 and a relative tolerance of 0.001 on a reduced Wan transformer. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md)
- The source reports LPIPS scores of 0.187 to 0.220 for decoded videos from the tested parallel configurations, compared with 0.121 for a repeat single-GPU run. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog25_Scaling_Video_Generation_Across_NVL72_Rack_with_TensorRT-LLM.md)
