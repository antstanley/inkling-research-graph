---
type: document
title: "Dynamo v1.5.0"
resource: https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md
description: Findings from the retrieved public document.
source_sha256: 632837398bf305ada70af778a55667942dc4302fdafb9bdb37618139ee3c1ab8
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- Dynamo v1.5.0 adds a built-in worker selection policy that ranks workers first by active request load and then by device KV cache prefix overlap. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- Dynamo v1.5.0 publishes frontend detokenization counters once per stream to prevent cumulative overcounting, while preserving partial metrics when streams end early. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)

## Extracted text segment 2

- The KV DC Relay derives model readiness by namespace, pool query semantics, and per-worker load observations from deployment cards and the ActiveLoad stream. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- Dynamo captures and restores checkpoints using standalone Snapshot resources and identifies restore compatibility with a SHA-256 fingerprint. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)

## Extracted text segment 3

- With opt-in frontend decoding enabled, Dynamo decodes each image once and sends the RGB pixels and a content hash directly to the encode worker in one NIXL transfer. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- The release notes report that reusing an 8 KiB buffer across frames and reading the codec setting once per request reduced single-token frame encoding time from 312 ns to 232 ns. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)

## Extracted text segment 4

- Dynamo's opt-in S3 trace sink batches request records as gzipped JSONL and waits for the final flush during shutdown. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- Dynamo's TCP request and response paths support opt-in TLS, with optional mutual TLS that verifies client certificates. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)

## Extracted text segment 5

- Dynamo validates Responses and Anthropic requests after converting them to the shared Chat format and returns HTTP 400 for invalid input before sending it to the backend. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- Dynamo serializes router request intake within each session and uses guarded rollback to prevent cancellations during intake from corrupting router state. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)

## Extracted text segment 6

- Dynamo Router uses a single publisher task that retains only the latest load snapshot for each worker and data-parallel rank, bounding the amount of pending state. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- The vLLM encode worker now uses the same capacity-bounded LRU cache for image embeddings as the prefill and decode workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)

## Extracted text segment 7

- The release notes report 6.05 GB of resident memory at 1.9 million requests when vLLM handlers retained abort-monitor tasks after normal completion. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- The SGLang gRPC sidecar now consumes token IDs and log probability metadata as incremental updates for each chunk. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)

## Extracted text segment 8

- Kubernetes discovery now treats updates to existing endpoint IDs as upserts, allowing metadata changes to propagate. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- Dynamo ships a single experimental CPU-only sidecar image that bundles executables for SGLang, TensorRT-LLM, and vLLM. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)

## Extracted text segment 9

- The Dynamo v1.5.1 release notes state that router overload hints raised while handling requests expire after one second, allowing recovered workers to return to rotation without a restart. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- Dynamo v1.5.1 restricts media-fetch connections from Python workers and the Rust frontend to validated addresses while retaining TLS verification of the original hostname. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)

## Extracted text segment 10

- The release notes attribute HTTP 500 responses on every SGLang sidecar inference request to a protocol mismatch with the bundled SGLang version. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
- The release notes report that decoding the final frame of some H.264 videos with PyNvVideoCodec 2.2.3 crashes the serving worker, causing later requests to fail until it restarts. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-5-0.md)
