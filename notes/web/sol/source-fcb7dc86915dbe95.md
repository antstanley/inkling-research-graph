---
type: document
title: "v1.6.2"
resource: https://docs.nvidia.com/dynamo/v1.6.2/llms.txt
description: Findings from the retrieved public document.
source_sha256: 470e5e620795b54fb1f3bc07171740d9da8c82beb18a74e5cca13d37b70004c1
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Dynamo's Kubernetes frontend can route a request to the worker most likely to have its prompt prefix in cache. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)
- Dynamo supports disaggregated serving on Kubernetes by assigning prefill and decode to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)

## Extracted text segment 2

- Dynamo's disaggregated serving assigns prefill and decoding to separate workers. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)
- After a worker fails, Dynamo preserves token state and reissues in-flight requests on healthy workers. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)

## Extracted text segment 3

- In Dynamo, SGLang assigns prefill and decode to different workers and transfers the KV cache over RDMA. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)
- Dynamo's embedding cache stores vision encoder outputs so repeated multimodal inputs can reuse them. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)

## Extracted text segment 4

- Dynamo’s GPU-sharing benchmark uses a baseline with one Qwen3-4B model on each of eight A100 GPUs. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)
- The Dynamo documentation describes an Inkling deployment on B200 GPUs that uses SGLang to handle multimodal inputs. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)

## Extracted text segment 5

- Dynamo provides a mock engine for running workflows without an actual GPU backend. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)
- Dynamo Snapshot uses CUDA and host checkpointing to restore warm inference workers on Kubernetes. [Primary source](https://docs.nvidia.com/dynamo/v1.6.2/llms.txt)
