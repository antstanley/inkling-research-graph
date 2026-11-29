---
type: document
title: "v1.3.0"
resource: https://docs.nvidia.com/dynamo/v1.3.0/llms.txt
description: Findings from the retrieved public document.
source_sha256: d4e332e34309de2198a4551d5fca4b1bff3d57d92f7cda8e8a89bb35da5db666
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Dynamo Snapshot restores warm inference workers on Kubernetes using both CUDA and host checkpointing. [Primary source](https://docs.nvidia.com/dynamo/v1.3.0/llms.txt)
- DynoSim uses workload-driven discrete-event simulation to map Pareto frontiers for Dynamo serving before validation on a real cluster. [Primary source](https://docs.nvidia.com/dynamo/v1.3.0/llms.txt)

## Extracted text segment 2

- Dynamo preserves token state and reissues in-flight requests on healthy workers when the original worker fails. [Primary source](https://docs.nvidia.com/dynamo/v1.3.0/llms.txt)
- Dynamo caches vision encoder embeddings so repeated multimodal content can bypass re-encoding. [Primary source](https://docs.nvidia.com/dynamo/v1.3.0/llms.txt)

## Extracted text segment 3

- Dynamo's KV cache-aware router selects workers based on the combined cost of prefill and decode. [Primary source](https://docs.nvidia.com/dynamo/v1.3.0/llms.txt)
- Dynamo's KVBM provides a write-through KV cache across GPU, host memory, SSD, and remote storage. [Primary source](https://docs.nvidia.com/dynamo/v1.3.0/llms.txt)

## Extracted text segment 4

- The Inkling recipe targets SGLang serving on eight B200 GPUs. [Primary source](https://docs.nvidia.com/dynamo/v1.3.0/llms.txt)
- The GLM-5 NVFP4 recipe uses Dynamo and SGLang for disaggregated serving across five GB200 nodes. [Primary source](https://docs.nvidia.com/dynamo/v1.3.0/llms.txt)
