---
type: document
title: "Utilities for tokenizers · Hugging Face"
resource: https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils
description: Findings from the retrieved public document.
source_sha256: 773ef05a1d759363156e2e5058451c56f85b551019d255b391dd9c0af616eee0
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The documentation catalogs tokenizer utilities and focuses on PreTrainedTokenizerBase, which implements methods shared by PreTrainedTokenizer and PreTrainedTokenizerFast. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)
- The longest padding option pads sequences to the length of the longest sequence in the batch. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)

## Extracted text segment 2

- Fast tokenizers that inherit from PreTrainedTokenizerFast can return the start and end character offsets for each token. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)
- When control-token sanitization is enabled, the tokenizer encodes control tokens supplied in messages, tools, documents, or template variables as ordinary text. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)

## Extracted text segment 3

- The tokenizer's decode method accepts batches directly and returns one decoded string per sequence. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)
- The stride parameter sets how many tokens are shared between a truncated sequence and its overflow. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)

## Extracted text segment 4

- The tokenizer exposes its vocabulary as a dictionary that maps each token to its index. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)
- The tokenizer provides a stateful parser that processes streamed model responses incrementally. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)

## Extracted text segment 5

- The tokenizer’s vocabulary-saving method writes both its vocabulary and any added tokens. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)
- A character span uses an inclusive start index and an exclusive end index in the original string. [Primary source](https://huggingface.co/docs/transformers/main/en/internal/tokenization_utils)
