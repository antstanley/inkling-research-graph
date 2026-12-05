---
type: document
title: "verl Integration"
resource: https://docs.nvidia.com/dynamo/dev/reinforcement-learning/verl-integration.md
description: Findings from the retrieved public document.
source_sha256: fc131219c08ae508d40071919cd3c8b9fde5e6f20401d6373bc440496f0bc880
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The experimental verl recipe runs asynchronous rollouts through a shared Dynamo frontend backed by vLLM workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/verl-integration.md)
- The documentation reports that a locally patched Dynamo 1.7.0 RC5 run completed eight training steps with Qwen3.5-35B-A3B on 16 B200 GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/verl-integration.md)

## Extracted text segment 2

- The metrics sidecar repeatedly discovers worker endpoints during training and records a separate snapshot for each worker. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/verl-integration.md)
- The recipe applies policy updates through a colocated CUDA IPC path. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/verl-integration.md)
