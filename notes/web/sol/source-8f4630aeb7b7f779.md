---
type: document
title: "TensorRT-LLM/docs/source/blogs/tech_blog/blog31_Dense_DWDP_Extending_Distributed_Weight_Data_Parallelism_to_Dense_Weights_on_Vera_Rubin_NVL72.md at main · NVIDIA/TensorRT-LLM · Git"
resource: https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog31_Dense_DWDP_Extending_Distributed_Weight_Data_Parallelism_to_Dense_Weights_on_Vera_Rubin_NVL72.md
description: Findings from the retrieved public document.
source_sha256: 378e7b644000b1b34d5ad851a573c4c0f9df41ef780b00cb6f3b503de8f98ed6
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Dense DWDP stores a row shard of each covered layer’s weights on each GPU and gathers the full weights over NVLink two layers before execution. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog31_Dense_DWDP_Extending_Distributed_Weight_Data_Parallelism_to_Dense_Weights_on_Vera_Rubin_NVL72.md)
- NVIDIA reports that Dense DWDP freed 52.7 GiB of GPU memory per Kimi-K3 context GPU on Vera Rubin NVL72. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog31_Dense_DWDP_Extending_Distributed_Weight_Data_Parallelism_to_Dense_Weights_on_Vera_Rubin_NVL72.md)

## Extracted text segment 2

- Dense DWDP waits for a slot's current readers to finish before overwriting it, and compute waits for the new copy to finish before reading it. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog31_Dense_DWDP_Extending_Distributed_Weight_Data_Parallelism_to_Dense_Weights_on_Vera_Rubin_NVL72.md)
- Across eight Kimi-K3 benchmark points, the source reports that dense DWDP increased output throughput per GPU by 6.1% to 19.1%, with a median gain of 12.5%. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog31_Dense_DWDP_Extending_Distributed_Weight_Data_Parallelism_to_Dense_Weights_on_Vera_Rubin_NVL72.md)

## Extracted text segment 3

- The source reports that dense DWDP shards replicated dense weights and frees 52.7 GiB of HBM per Kimi-K3 context GPU. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog31_Dense_DWDP_Extending_Distributed_Weight_Data_Parallelism_to_Dense_Weights_on_Vera_Rubin_NVL72.md)
- The source reports 6.1% to 19.1% higher output throughput per GPU along the Pareto curve on Vera Rubin NVL72. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog31_Dense_DWDP_Extending_Distributed_Weight_Data_Parallelism_to_Dense_Weights_on_Vera_Rubin_NVL72.md)
