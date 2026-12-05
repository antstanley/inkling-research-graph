---
type: document
title: "Run SWE-bench Verified with Harbor, Pi, and Substrate"
resource: https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md
description: Findings from the retrieved public document.
source_sha256: 05ee2364abc539cf861bc3648568e43223b223172876d74a448e43d738ebbfa3
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The tutorial walks through a single SWE-bench Verified task using Harbor and Pi in an Agent Substrate sandbox. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)
- For each trial, Harbor creates a sandbox actor, runs Pi and the task verifier inside it, collects the results, and deletes the actor. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)

## Extracted text segment 2

- The tutorial uses a task-specific image and a shared guest image. Both are referenced by the ActorTemplate, which creates a fresh actor for each trial. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)
- The single-task walkthrough uses cached dependencies to rebuild the modified repository offline, while Pi requires access to the inference endpoint. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)

## Extracted text segment 3

- Harbor runs as a Kubernetes Job, while Pi and the verifier execute inside Substrate actors. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)
- The source reports 13 passing tests and two failing tests for the example trial. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)

## Extracted text segment 4

- The source reports that a measured Bash call lasted about one second alongside model requests in a separate Qwen3-8B trace. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)
- A Harbor concurrency slot covers environment setup, agent setup, execution, verification, and cleanup. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)

## Extracted text segment 5

- Each fresh trial incurs the cost of installing the runtime. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)
- The workflow keeps actors resident for the duration of each trial. [Primary source](https://docs.nvidia.com/dynamo/dev/agents/sandboxed-coding-agents.md)
