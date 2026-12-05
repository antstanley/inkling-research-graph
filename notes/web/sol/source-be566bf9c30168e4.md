---
type: document
title: "SmolLM3 · Hugging Face"
resource: https://huggingface.co/docs/transformers/model_doc/smollm3
description: Findings from the retrieved public document.
source_sha256: 4dd7dcb5a698817bd7a5e67ee827f82fe5a40384ced023e7cb8042c1789daea4
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- SmolLM3 uses grouped query attention in its Transformer decoder to reduce the size of the key-value cache. [Primary source](https://huggingface.co/docs/transformers/model_doc/smollm3)
- The Transformers documentation demonstrates using bitsandbytes to represent SmolLM3 weights at 4-bit precision. [Primary source](https://huggingface.co/docs/transformers/model_doc/smollm3)

## Extracted text segment 2

- SmolLM3ForCausalLM computes next-token prediction loss when labels are provided. [Primary source](https://huggingface.co/docs/transformers/model_doc/smollm3)
- SmolLM3 can reuse cached attention keys and values to speed up sequential decoding. [Primary source](https://huggingface.co/docs/transformers/model_doc/smollm3)

## Extracted text segment 3

- SmolLM3 token classification accepts input embeddings directly, allowing callers to control how tokens are mapped to vectors. [Primary source](https://huggingface.co/docs/transformers/model_doc/smollm3)
- SmolLM3 question answering uses the labeled span’s start and end token positions to compute the training loss. [Primary source](https://huggingface.co/docs/transformers/model_doc/smollm3)
