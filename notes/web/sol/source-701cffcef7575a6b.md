---
type: document
title: "TensorRT-LLM/docs/source/models/visual-generation.md at main · NVIDIA/TensorRT-LLM · GitHub"
resource: https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/models/visual-generation.md
description: Findings from the retrieved public document.
source_sha256: 27ad0655d0bc5a746e9290abe6d63df149a33866dacce25cfd4b621e0da887f5
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- TensorRT-LLM VisualGen provides a unified inference stack for diffusion models through a pipeline separate from LLM inference. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/models/visual-generation.md)
- VisualGen's step caching skips transformer computation when the change between consecutive denoising steps is small. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/models/visual-generation.md)

## Extracted text segment 2

- VisualGen captures transformer forward calls in CUDA graphs during denoising and replays them at later steps with compatible inputs. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/models/visual-generation.md)
- TeaCache reuses transformer outputs to skip computation when timestep embeddings change slowly between denoising steps. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/models/visual-generation.md)

## Extracted text segment 3

- VisualGen runs diffusion inference within TensorRT-LLM and coordinates multi-GPU execution through worker processes that communicate over ZeroMQ. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/models/visual-generation.md)
- An idle MiniMax-H3 pipeline backs up persistent GPU allocations in host RAM, frees their GPU memory, and restores them at the same addresses on wake. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/models/visual-generation.md)
