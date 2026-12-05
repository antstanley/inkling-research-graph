---
type: document
title: "v1.5.0"
resource: https://docs.nvidia.com/dynamo/v1.5.0/llms.txt
description: Findings from the retrieved public document.
source_sha256: 040e850a3ec20a31e4f4e4f95b6a4ea1f8f2d1e5f6fbbf4074a3c7bd02b92b5e
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Dynamo can run the prefill and decode phases of inference in separate Kubernetes worker pools. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)
- Dynamo can keep a request in progress after a worker fails by retrying it on a healthy worker. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)

## Extracted text segment 2

- Dynamo's disaggregated serving assigns prefill and decoding to separate workers. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)
- Dynamo cancels work in progress at both the frontend and the workers when a client disconnects. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)

## Extracted text segment 3

- Dynamo’s Profiler automatically evaluates prefill and decode parallelism and generates deployment configurations based on service-level objectives. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)
- SGLang can assign prefill and decoding to separate workers in Dynamo. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)

## Extracted text segment 4

- SGLang diffusion language models generate text by refining their output over multiple iterations. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)
- The Dynamo deployment recipe for GLM-5 NVFP4 uses SGLang and distributes serving across five GB200 nodes. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)

## Extracted text segment 5

- DynoSim uses workload-driven discrete-event simulation to map Pareto frontiers for the Dynamo serving stack before validation on a real cluster. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)
- NVIDIA reports that Dynamo’s Flash Indexer tracks cached KV blocks across all inference workers at 170 million operations per second. [Primary source](https://docs.nvidia.com/dynamo/v1.5.0/llms.txt)
