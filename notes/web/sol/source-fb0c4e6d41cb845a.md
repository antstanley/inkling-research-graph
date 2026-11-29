---
type: document
title: "Generation · Hugging Face"
resource: https://huggingface.co/docs/transformers/main/en/main_classes/text_generation
description: Findings from the retrieved public document.
source_sha256: a360e994b44f483bf4d61b184f9ad784da06ed89ac007883fa005d153d28e4e6
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- A GenerationConfig instance sets the parameters for the text generation method. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)
- The max_new_tokens parameter caps the number of newly generated tokens, excluding tokens in the prompt. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)

## Extracted text segment 2

- In speculative decoding, the assistant proposes a configured number of candidate tokens for the target model to check in each iteration. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)
- GenerationConfig can extract generation parameters from a legacy model configuration into a standalone configuration. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)

## Extracted text segment 3

- GenerationMixin gives model classes methods for autoregressive text generation. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)
- The compute_transition_scores method retrieves scores for the tokens selected during generation. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)

## Extracted text segment 4

- The scheduler selects requests for the next batch using the available token budget, KV cache read budget, and its prioritization rules. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)
- When the generation loop resumes after a pause, it retains its cache and in-flight requests. [Primary source](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)
