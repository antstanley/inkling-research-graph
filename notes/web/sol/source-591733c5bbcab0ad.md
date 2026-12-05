---
type: document
title: "GitHub - Dao-AILab/flash-attention: Fast and memory-efficient exact attention · GitHub"
resource: https://github.com/Dao-AILab/flash-attention
description: Findings from the retrieved public document.
source_sha256: 7bb7c1a45f8d6d506bc390d93b827c3aa98e42d181af4a15ae894ad58735ddc9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The FlashAttention-3 beta targets Hopper GPUs and supports forward and backward passes in FP16 and BF16, with forward passes also available in FP8. [Primary source](https://github.com/Dao-AILab/flash-attention)
- During incremental decoding, FlashAttention can append new keys and values to the existing cache and compute attention over the updated cache in one kernel. [Primary source](https://github.com/Dao-AILab/flash-attention)

## Extracted text segment 2

- FlashAttention 2.1 aligns the causal mask to the bottom-right corner of the attention matrix when query and key sequence lengths differ. [Primary source](https://github.com/Dao-AILab/flash-attention)
- The source reports that FlashAttention uses one-tenth as much memory as standard attention at a sequence length of 2K. [Primary source](https://github.com/Dao-AILab/flash-attention)
