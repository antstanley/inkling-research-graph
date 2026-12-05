---
type: document
title: "Writing Unified Backends"
resource: https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md
description: Findings from the retrieved public document.
source_sha256: 8ca1db4d2d57ba433876aa98c00330f002c94664da226de23cd6a52491d3c802
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Dynamo's unified backend lets custom engines follow the same lifecycle contract as built-in backends. The engine runs inference, while Dynamo handles registration, request serving, cancellation monitoring, and shutdown. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)
- Dynamo's unified backend supports aggregated inference with token inputs and outputs, plus disaggregated serving for supported engines. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)

## Extracted text segment 2

- The Python engine streams output chunks for one request per generator invocation and can run multiple invocations concurrently. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)
- The Rust conformance suite checks that Python engine cleanup succeeds before startup and on repeated calls. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)

## Extracted text segment 3

- The guide explains how to build a standalone Rust backend that owns its inference engine and serves requests through Dynamo’s shared LLMEngine interface. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)
- Dynamo’s shared backend crate manages model registration, the serving loop, graceful shutdown, metrics, and request cancellation. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)

## Extracted text segment 4

- Dynamo falls back to round-robin routing when the engine leaves its KV cache metadata unset. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)
- The Rust backend conformance kit checks that cancelling generation mid-stream ends the stream within two seconds. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)

## Extracted text segment 5

- The Docker Compose example puts NATS, etcd, the Python frontend, and the backend on one network. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)
- The Rust mocker backend uses a single shared scheduler to drive concurrent streams through a fan-out task and per-request channels. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/backends/custom-backend/writing-unified-backends.md)
