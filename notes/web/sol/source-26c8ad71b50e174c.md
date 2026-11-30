---
type: document
title: "Writing Unified Backends"
resource: https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-unified-backends.md
description: Findings from the retrieved public document.
source_sha256: c0d33d59b2fc8480272cc58be0ea5524967054b5d5b0bdacda3689ccb6d74b19
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Custom unified backend engines run inference while Dynamo manages model registration, request serving, cancellation monitoring, and graceful shutdown. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-unified-backends.md)
- The Python unified backend streams response chunks through an asynchronous generator and can serve multiple requests concurrently. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-unified-backends.md)

## Extracted text segment 2

- The worker calls on_endpoint_ready once after creating the serving endpoint and before registering it with discovery or serving requests. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-unified-backends.md)
- The Rust conformance kit checks that engine cleanup succeeds before startup and can be called twice in succession. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-unified-backends.md)

## Extracted text segment 3

- The guide describes a Dynamo unified backend as a standalone Rust binary that owns its inference engine and serves requests through the shared LLMEngine contract. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-unified-backends.md)
- The dynamo-backend-common crate handles model registration, request serving, graceful shutdown, metrics, and cancellation. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-unified-backends.md)

## Extracted text segment 4

- Dynamo's Rust backend stream contract requires exactly one terminal item, which must be the final item emitted. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-unified-backends.md)
- Dynamo's Rust backend conformance kit checks that a stream terminates within two seconds of mid-stream cancellation. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-unified-backends.md)
