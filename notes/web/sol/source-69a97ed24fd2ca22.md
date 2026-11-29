---
type: document
title: "Extending Context is Hard | kaiokendev"
resource: https://kaiokendev.github.io/context
description: Findings from the retrieved public document.
source_sha256: 091d74e47e6383f2207ff12c3cfca8b56e50e4e6cb9b923e093e85776102abbf
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The write-up explores how to fine-tune LLaMa for sequences longer than its pre-training length of 2,048 tokens. [Primary source](https://kaiokendev.github.io/context)
- The write-up reports that Mohtashami et al. achieved perfect retrieval across a 32,000-token window with LLaMa 7B by combining landmark tokens with windowed attention. [Primary source](https://kaiokendev.github.io/context)

## Extracted text segment 2

- The ReLU self-attention study reports that output variance increases with input sequence length, destabilizing training. [Primary source](https://kaiokendev.github.io/context)
- Ruoss et al. report that randomized positional encoding improved test accuracy on unseen sequence lengths by 12.0% on average in an evaluation of 6,000 models across 15 algorithmic reasoning tasks. [Primary source](https://kaiokendev.github.io/context)

## Extracted text segment 3

- The author reports that LLaMa 13B generated coherent text beyond 3,000 tokens after its rotary position indices were made to wrap every 2,048 tokens, without additional fine-tuning. [Primary source](https://kaiokendev.github.io/context)
- Lightman et al. report that their process-supervised model solved 78% of problems in a representative subset of the MATH test set. [Primary source](https://kaiokendev.github.io/context)

## Extracted text segment 4

- Ruoss et al. propose assigning tokens increasing, randomly selected position IDs that can contain gaps to simulate training on longer sequences. [Primary source](https://kaiokendev.github.io/context)
- Chiang and Cholak report that multiplying softmax attention logits by the logarithm of sequence length improves length extrapolation on the FIRST task. [Primary source](https://kaiokendev.github.io/context)
