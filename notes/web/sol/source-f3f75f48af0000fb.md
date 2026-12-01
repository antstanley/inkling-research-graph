---
type: document
title: "Mocker Trace Replay"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/mocker/mocker-offline-trace-replay.md
description: Findings from the retrieved public document.
source_sha256: f62a8efa52fbe23cd308497af6f2d17daeabe91ef5f64f2308b132349d0ffad9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Synthetic replay creates requests in memory with fixed input and output lengths and can space out their arrivals. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/mocker/mocker-offline-trace-replay.md)
- Online replay starts mock workers and runs the trace through the live runtime. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/mocker/mocker-offline-trace-replay.md)

## Extracted text segment 2

- Router queueing advances according to simulated time. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/mocker/mocker-offline-trace-replay.md)
- Offline disaggregated replay uses two stages with separate worker pools for prefill and decode. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/mocker/mocker-offline-trace-replay.md)
