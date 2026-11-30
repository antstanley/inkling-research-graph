---
type: document
title: "Dynamo v1.6.0"
resource: https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md
description: Findings from the retrieved public document.
source_sha256: 005c69f9235ac5c5247423d9072e0cd4d983d540de760e2040c20d720048dfea
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- Dynamo v1.6.0 adds pluggable request classification to the router, allowing it to delay, reorder, or redirect inference requests. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- The release notes report that moving chunk metrics into a typed field lowered mean inter-token latency by 6.21% and raised output token throughput by 5.57% in a local A/B test. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)

## Extracted text segment 2

- Dynamo’s experimental Planner Gym compares Planner, KEDA/HPA-style, reactive, and static autoscaling policies. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- Dynamo can use snapshots to recover failed SGLang and vLLM engines while retaining the worker Pod, including on single-node multi-GPU workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)

## Extracted text segment 3

- Dynamo added cache salt support to SGLang text workers so requests with different salts use separate KV cache entries. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- The release notes report that Claude trace export for a 216 MB project fell from 49 to 2.6 seconds, while peak resident memory fell from 2.3 to 1.3 GB. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)

## Extracted text segment 4

- Dynamo makes the etcd startup retry timeout configurable, defaults it to 120 seconds, and limits each connection attempt to the time left in the retry window. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- Dynamo copies of a preprocessed request share a single prompt token buffer to reduce cloning overhead during disaggregated prefill and migration. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)

## Extracted text segment 5

- Anthropic Messages streaming now opens a new block for text that follows a tool call. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- The virtual Planner publishes worker counts and the decision ID together in one etcd transaction. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)

## Extracted text segment 6

- Dynamo reports that adding a 1 ms delay to the NIXL progress thread reduced idle frontend CPU use from 200% to 1.9% per multimodal worker set. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- Dynamo shortens derived namespace labels that exceed Kubernetes' 63-byte limit by combining a readable prefix with a hash. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)

## Extracted text segment 7

- The release notes report that forwarding the prefill data-parallel rank to decode reduced bootstrap time on GLM-5.2 from 150–650 ms to 0.3–0.6 ms. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- SGLang workers return HTTP 400 when a request sends image, video, or audio content to a text-only model. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)

## Extracted text segment 8

- Dynamo discovery watches start with an Added event for each matching instance and a Resync snapshot, allowing clients to replace their state when a watch reopens. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- The release notes report that at equal load per GPU, GPU fractions retained 60–88% of dedicated-GPU throughput, while HAMi retained 45–73%. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)

## Extracted text segment 9

- Dynamo v1.6.2 returns HTTP 400 when a TensorRT-LLM prompt exceeds the engine's token limit and keeps the worker running. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- Dynamo v1.6.1 removes the emSign ECC Root CA - G3 from its updated trust bundles, causing TLS verification to fail for endpoints whose certificates chain to that root. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)

## Extracted text segment 10

- Dynamo upgraded every runtime image to Pillow 13 and used a uv override in the Frontend and Planner images because AIPerf pins Pillow 12.3. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
- Dynamo 1.6.1 restored missing package descriptions for three KVBM crates, enabling publication of those crates and their dependent crate, kvbm-engine. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-6-0.md)
