---
type: document
title: "Frontend Configuration Reference"
resource: https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md
description: Findings from the retrieved public document.
source_sha256: c3eb251b5b72869a9996cb0d9399d256c0708fc2d7c493301ef8b83718965e54
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Dynamo Frontend uses the environment variable as a fallback when the corresponding command-line argument is omitted. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)
- After the frontend commits HTTP headers for a streaming response, subsequent failures appear as error events in the stream, even if the HTTP status is 200. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)

## Extracted text segment 2

- Session affinity bindings synchronize across router replicas on a best-effort basis. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)
- The AIS prefill load model reduces the accounted load of only the oldest active prefill request on each worker. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)

## Extracted text segment 3

- During realtime transcription recovery, the frontend replays unfinished audio to a compatible warm replica in the original worker group while keeping the client WebSocket open. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)
- ZMQ is the default event publishing transport across all discovery backends when no event transport is configured. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)

## Extracted text segment 4

- The frontend documentation warns that combining histograms with different bucket boundaries can produce misleading latency quantiles. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)
- With a V2 parser that signals completion for each call, the frontend streams completed tool calls in call order once each call has an identity and its arguments form a valid JSON object. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)

## Extracted text segment 5

- Experimental image editing requires both the backend and the model to support conditioning on a reference image. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)
- A frontend serving text-only models can reject requests containing media before routing them to a worker. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/frontend-configuration.md)
