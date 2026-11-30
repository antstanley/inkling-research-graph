---
type: document
title: "Deprecations"
resource: https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md
description: Findings from the retrieved public document.
source_sha256: 5cc31ca1f6ed7104502ac7e60e5c5f2bcfaa849da95e42c3d7137050bd2ea740
reading_scope: Full extracted publisher body
reviewed_chunks: 12
---

## Extracted text segment 1

- Dynamo’s deprecation ledger reproduces GitHub release notes covering breaking changes, behavior changes, deprecations, and removals by release. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- In the upcoming Dynamo v1.8.0 release, the router policy file selects the worker-selection policy for each role. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 2

- The Dynamo operator serves the DGDR v1beta2 Request, Run, and Candidate APIs and starts their controllers by default. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- The mocker fits an AISimulate regression model to measured profiler data at startup. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 3

- During a rolling update, a worker that encounters a response plane mismatch serves the request on the frontend's response plane and logs a warning. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- Request classification runs synchronously under a router-wide lock. The router queues each gated request immediately and consults the gate before dispatch. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 4

- A single worker-selection plugin instance can receive callbacks from multiple threads concurrently. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- The release notes report that mean time to first token rose from 46 ms to 66 ms at 20 requests per second in a benchmark on one live Mocker worker. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 5

- Dynamo uses Grove’s v1alpha1 API while Grove stores resources as v1beta1. Dynamo’s Grove informers rely on the conversion webhook. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- Dynamo uses the GPU type from the node with the most GPUs when a deployment request omits the GPU SKU. It breaks ties using VRAM per GPU. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 6

- Dynamo now requires Python 3.11 or later, aligning its supported Python versions with SGLang. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- The Dynamo Router sends every request through the policy queue, including requests that face no contention. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 7

- Dynamo now rejects invalid event-plane settings at startup. Previously, a misspelled setting triggered a warning and selected ZMQ. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- Dynamo v1.5.0 promotes the CRD storage version from v1alpha1 to v1beta1 and updates its examples and Profiler output to use v1beta1. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 8

- Dynamo streams guided tool calls incrementally by default. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- Dynamo enables worker canary health checks by default in pods rendered by the operator. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 9

- The embedding worker returns one fixed-dimension, L2-normalized vector per input after pooling the token representations. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- Dynamo decodes H.264 and H.265 video inputs in hardware using NVIDIA NVDEC. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 10

- Dynamo’s GPU Memory Service attaches GPUs to workers through Kubernetes Dynamic Resource Allocation and now requires the stable API available in Kubernetes 1.34 and later. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- Dynamo replaced worker-level session affinity with trajectory-based tags for KV and radix caches. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 11

- Dynamo now uses a concurrent radix tree with anchor-aware branch sharding as its default backend for approximate KV routing. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- Dynamo’s GPU Memory Service now runs as an inter-pod sidecar that multiple workers can share. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)

## Extracted text segment 12

- Dynamo defaults to NATS Core/Event Plane with a local indexer for KV event transport. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
- The Dynamo Operator image bundles the CRDs, and an init container applies them automatically. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/deprecations.md)
