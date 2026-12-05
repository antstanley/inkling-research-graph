---
type: document
title: "[DO NOT MERGE][inkling2] Inkling2 RL training (Small + Mini): Megatron model, vLLM build + RL model class, colocated weight sync, host/disk optimizer by erictang000 · Pull Request "
resource: https://github.com/skyrl-project/SkyRL/pull/2730
description: Findings from the retrieved public document.
source_sha256: e99efa83714e9d37728870d13c8042b9826600104e7cafe32b6aaa057ae0188d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The change adds Inkling2 support to SkyRL’s Megatron training backend and vLLM rollouts. [Primary source](https://github.com/skyrl-project/SkyRL/pull/2730)
- Inkling 2 Mini runs a block-aligned span of core layers multiple times, reusing the same weights on each pass. [Primary source](https://github.com/skyrl-project/SkyRL/pull/2730)

## Extracted text segment 2

- The pull request introduces bounded-memory weight synchronization for colocated Megatron training and vLLM inference. [Primary source](https://github.com/skyrl-project/SkyRL/pull/2730)
- The review reports that node-local checkpoints require synchronous saves and must resume on the same nodes. [Primary source](https://github.com/skyrl-project/SkyRL/pull/2730)
