---
type: document
title: "GitHub - OpenRLHF/OpenRLHF: An Easy-to-use, Scalable and High-performance Agentic RL Framework based on Ray (PPO & DAPO & REINFORCE++ & VLM & TIS & vLLM & Ray & Async RL) · GitHub"
resource: https://github.com/OpenRLHF/OpenRLHF
description: Findings from the retrieved public document.
source_sha256: 89d3989b704bbbeef2c49379b0de1784e1c9ba2a196a4163cc0b20d18aad78c9
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- OpenRLHF uses Ray for distributed scheduling and can place the actor, reward, reference, and critic models on different GPUs. [Primary source](https://github.com/OpenRLHF/OpenRLHF)
- OpenRLHF runs generation and training through a shared agent pipeline that takes tokens as input and returns tokens as output. [Primary source](https://github.com/OpenRLHF/OpenRLHF)

## Extracted text segment 2

- OpenRLHF runs all reinforcement learning training through its agent execution pipeline. [Primary source](https://github.com/OpenRLHF/OpenRLHF)
- In OpenRLHF's default single-turn mode, a user-supplied Python function can compute rewards during training. [Primary source](https://github.com/OpenRLHF/OpenRLHF)

## Extracted text segment 3

- OpenRLHF checkpoints contain only adapter weights when training with LoRA or QLoRA. [Primary source](https://github.com/OpenRLHF/OpenRLHF)
- OpenRLHF's asynchronous training mode generates rollouts while model training is underway. [Primary source](https://github.com/OpenRLHF/OpenRLHF)
