---
type: document
title: "Compatibility"
resource: https://docs.nvidia.com/dynamo/dev/reference/compatibility.md
description: Findings from the retrieved public document.
source_sha256: bfc389c627dc2882a599ee088d0d3c55a00b1f4a43b88b22e9869dac1fec0740
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Dynamo supports frontend and worker pairings across the current release and the two preceding release lines, with either component able to run the newer version. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/compatibility.md)
- When several WorkerSets are ready, the Dynamo frontend selects one randomly with weights based on worker count, then applies the configured routing policy within the selected set. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/compatibility.md)

## Extracted text segment 2

- The source documents CUDA toolkit versions and minimum driver requirements by Dynamo release and backend. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/compatibility.md)
- The source describes a symmetric matrix that shows whether pairs of features work together. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/compatibility.md)

## Extracted text segment 3

- vLLM uses LoRA adapter affinity to make KV-aware routing decisions. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/compatibility.md)
- In SGLang 0.5.23, multimodal KV-aware routing matches only the text preceding the first image or video block. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/compatibility.md)

## Extracted text segment 4

- Dynamo’s TensorRT-LLM backend supports image URLs and precomputed embeddings in both EP/D and E/P/D multimodal flows. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/compatibility.md)
- Multimodal KV-aware routing requires workers to publish KV events and enable block reuse. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/compatibility.md)
