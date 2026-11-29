---
type: document
title: "v1.7.0"
resource: https://docs.nvidia.com/dynamo/v1.7.0/llms.txt
description: Findings from the retrieved public document.
source_sha256: f4bbcca5dee34e6ab4afefd8b103516977710cdfc5638ec307653ab72b7d9658
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- Dynamo's disaggregated serving configuration assigns prefill and decode to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)
- The Dynamo Frontend can route a request to the worker most likely to have cached its prompt prefix. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)

## Extracted text segment 2

- Dynamo's KV-aware router selects inference workers based on reusable cache state and expected active load. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)
- Dynamo preserves token state after a worker fails and reissues in-flight requests to healthy workers. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)

## Extracted text segment 3

- Dynamo’s Planner uses engine performance models and traffic forecasts to scale prefill and decode replicas. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)
- In Dynamo, SGLang assigns prefill and decode to separate workers. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)

## Extracted text segment 4

- Dynamo can run vision encoding on a dedicated worker so it can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)
- NVIDIA's Inkling recipe pairs GB300 and vLLM for long-context agent workloads and B200 and SGLang for multimodal input. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)

## Extracted text segment 5

- Dynamo’s performance optimization workflow benchmarks a confirmed baseline and compares candidate changes against it. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)
- Dynamo’s Mocker engine lets developers run workflows without a GPU backend. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)

## Extracted text segment 6

- Dynamo's NIXL Connect Python library uses RDMA to accelerate dynamic data transfers between workers in a Dynamo graph. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)
- DynoSim uses workload-driven discrete-event simulation to map Pareto frontiers for Dynamo serving before validation on a real cluster. [Primary source](https://docs.nvidia.com/dynamo/v1.7.0/llms.txt)
