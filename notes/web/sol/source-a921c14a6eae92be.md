---
type: document
title: "Supported Models - vLLM"
resource: https://docs.vllm.ai/en/latest/models/supported_models/
description: Findings from the retrieved public document.
source_sha256: fc5c9b6b1bfc5ad0ed9896c788317a58885bce8389e21e578c5f77dde6f6f189
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- vLLM supports generative and pooling models, and its documentation lists implemented architectures for each task. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)
- vLLM uses each custom attention module’s unique layer index to key its KV cache. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)

## Extracted text segment 2

- MatrixHub caches models from upstream hubs and serves them within a private network through a Hugging Face-compatible API. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)
- The vLLM documentation lists models whose official support relies exclusively on the Transformers modeling backend. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)

## Extracted text segment 3

- The source says the ROCm version of vLLM supports context lengths of up to 4096 tokens for Mistral and Mixtral. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)
- Nemotron Labs Diffusion uses masked block diffusion as its default generation mode. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)

## Extracted text segment 4

- vLLM converts Gemma 4 video inputs into text and image frames before passing them to the model. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)
- Muse Glimmer checkpoints with a vision configuration accept images and video in vLLM. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)

## Extracted text segment 5

- vLLM provides a WebSocket endpoint for streaming speech transcription. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)
- vLLM's strict consistency test compares model output with HuggingFace Transformers output under greedy decoding. [Primary source](https://docs.vllm.ai/en/latest/models/supported_models/)
