---
type: document
title: "Llama · Hugging Face"
resource: https://huggingface.co/docs/transformers/main/en/model_doc/llama
description: Findings from the retrieved public document.
source_sha256: df86523f3bf6c1c1ae57ff7892bce5d480ec05432dff259368bc87baf40fa9c9
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The documentation describes the original Llama family as spanning 7 billion to 65 billion parameters. [Primary source](https://huggingface.co/docs/transformers/main/en/model_doc/llama)
- Quantization reduces model memory requirements by storing weights at lower precision. [Primary source](https://huggingface.co/docs/transformers/main/en/model_doc/llama)

## Extracted text segment 2

- The Llama tokenizer uses byte-level byte-pair encoding. [Primary source](https://huggingface.co/docs/transformers/main/en/model_doc/llama)
- LlamaForCausalLM shifts the supplied labels internally when computing the language modeling loss. [Primary source](https://huggingface.co/docs/transformers/main/en/model_doc/llama)

## Extracted text segment 3

- LlamaForCausalLM returns a prediction score for each vocabulary token before applying softmax. [Primary source](https://huggingface.co/docs/transformers/main/en/model_doc/llama)
- The question-answering model uses the start and end positions of the labeled span to compute its training loss. [Primary source](https://huggingface.co/docs/transformers/main/en/model_doc/llama)
