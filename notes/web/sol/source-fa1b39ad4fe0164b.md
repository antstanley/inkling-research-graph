---
type: document
title: "GitHub - BlinkDL/RWKV-LM: RWKV (pronounced RwaKuv) is an RNN with great LLM performance, which can also be directly trained like a GPT transformer (parallelizable). We are at RWKV-"
resource: https://github.com/BlinkDL/RWKV-LM
description: Findings from the retrieved public document.
source_sha256: 282d586e83421d223d704554189542126833da0b7eeb54a52cadd922c7e39a55
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The source describes RWKV-7 as updating its recurrent state through in-context gradient descent at every token. [Primary source](https://github.com/BlinkDL/RWKV-LM)
- The source reports training a 7.2-billion-parameter RWKV-7 model at 305,000 tokens per second on 32 H100 GPUs. [Primary source](https://github.com/BlinkDL/RWKV-LM)

## Extracted text segment 2

- RWKV uses the current hidden state to compute the hidden state at the next position. [Primary source](https://github.com/BlinkDL/RWKV-LM)
- The source explains that RWKV can process training sequences in parallel because each channel’s decay rate is independent of the input data. [Primary source](https://github.com/BlinkDL/RWKV-LM)

## Extracted text segment 3

- RWKV-5 uses multiple heads and applies LayerNorm separately to each head, which the source describes as GroupNorm. [Primary source](https://github.com/BlinkDL/RWKV-LM)
- RWKV-3 GPT mode applies an extra layer normalization immediately after the token embedding. [Primary source](https://github.com/BlinkDL/RWKV-LM)

## Extracted text segment 4

- The proposed RWKV language model alternates time-mix and channel-mix layers. [Primary source](https://github.com/BlinkDL/RWKV-LM)
- The proposed top-p-x sampling method retains every token whose probability exceeds x in addition to the tokens selected by top-p. [Primary source](https://github.com/BlinkDL/RWKV-LM)
