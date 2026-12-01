---
type: document
title: "Mocker Trace Replay"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/mocker/mocker-offline-trace-replay.md
description: Findings from the retrieved public document.
source_sha256: d4aeb86334fb38a37eba2bc4dbbf728374fd3d5781d291d5556b9a29ab973554
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Synthetic replay generates requests in memory with fixed input and output lengths and optional spacing between arrivals. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/mocker/mocker-offline-trace-replay.md)
- In closed-loop replay of a multi-turn session, each later turn waits for the previous turn to finish and for the explicit or inferred inter-turn delay to elapse. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/mocker/mocker-offline-trace-replay.md)

## Extracted text segment 2

- In offline replay, the KV router uses simulated time to manage its request queue. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/mocker/mocker-offline-trace-replay.md)
- The Dynamo replay report includes simulated elapsed time, actual runtime, and throughput for both requests and tokens. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/mocker/mocker-offline-trace-replay.md)
