---
type: document
title: "llama.cpp/tools/completion/README.md at master · MrJackSpade/llama.cpp · GitHub"
resource: https://github.com/MrJackSpade/llama.cpp/blob/master/tools/completion/README.md
description: Findings from the retrieved public document.
source_sha256: 02be45500eba87863e46656a132e8abc458676af280a7024f77a27b1ac1de83d
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The source describes llama.cpp as a C/C++ implementation that supports optional 4-bit quantization to speed up inference and reduce memory use. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/completion/README.md)
- The example program supports conversational inference with a built-in Jinja chat template. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/completion/README.md)

## Extracted text segment 2

- The completion program can constrain generated text with a BNF-like grammar. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/completion/README.md)
- The completion program can cache prompt state to speed up startup. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/completion/README.md)

## Extracted text segment 3

- The llama.cpp keep option specifies how many tokens from the initial prompt to preserve when the context resets. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/completion/README.md)
- Top-k sampling limits each next-token choice to the k candidates with the highest predicted probabilities. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/completion/README.md)

## Extracted text segment 4

- When Exclude Top Choices activates, it keeps the least probable token among those that meet the probability threshold and removes the others in that group. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/completion/README.md)
- Top-nσ sampling limits next-token selection to candidates whose pre-softmax logits are within n standard deviations of the highest logit. [Primary source](https://github.com/MrJackSpade/llama.cpp/blob/master/tools/completion/README.md)
