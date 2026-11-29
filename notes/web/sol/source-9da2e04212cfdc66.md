---
type: document
title: "v1.5.1"
resource: https://docs.nvidia.com/dynamo/v1.5.1/llms.txt
description: Findings from the retrieved public document.
source_sha256: b8958e41b5e789297111d8c9447d96e0dd9d14156ec1b0a8932a7ee6db608f5a
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Dynamo's disaggregated serving mode assigns prefill and decoding to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)
- Dynamo's request migration preserves in-flight generations after a worker failure or shutdown by retrying them on a healthy worker. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)

## Extracted text segment 2

- Dynamo's KV-aware router selects workers based on reusable cache state and projected active load. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)
- Dynamo preserves token state after a worker fails and reissues in-flight requests on healthy workers. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)

## Extracted text segment 3

- Dynamo's Planner uses engine performance models and traffic forecasts to scale prefill and decode replicas. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)
- Dynamo's SGLang integration assigns prefill and decode to separate workers. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)

## Extracted text segment 4

- Dynamo’s diffusion deployment documentation covers models that generate images, video, audio, and text. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)
- Dynamo’s performance optimization workflow measures a confirmed baseline and compares it with candidate changes. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)

## Extracted text segment 5

- DynoSim uses workload-driven discrete-event simulation to map Pareto frontiers for Dynamo serving before validation on real clusters. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)
- NVIDIA reports that Dynamo’s Flash Indexer tracks cached KV blocks across all inference workers at 170 million operations per second. [Primary source](https://docs.nvidia.com/dynamo/v1.5.1/llms.txt)
