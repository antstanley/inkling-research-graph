---
type: document
title: "RL Integration Reference"
resource: https://docs.nvidia.com/dynamo/dev/reinforcement-learning/rl-integration-reference.md
description: Findings from the retrieved public document.
source_sha256: d7aa2050ee72c98189e0c9f39b74be977ca0b5bd8220d02a75eac27f961bad2e
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo uses a shared frontend for rollout inference and directs operations that change worker state to selected workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/rl-integration-reference.md)
- The rollout framework controls retries, suppresses duplicates, handles partial rollouts, and decides which samples to accept. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/rl-integration-reference.md)

## Extracted text segment 2

- A Dynamo worker’s reported weight version reflects its most recent declaration and can become stale when weights are loaded outside Dynamo. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/rl-integration-reference.md)
- Dynamo supports token input through OpenAI-compatible routes for vLLM, SGLang, and TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/rl-integration-reference.md)
