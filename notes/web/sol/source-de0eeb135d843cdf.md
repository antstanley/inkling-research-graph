---
type: document
title: "Flash Indexer: A Story of Inter-Galactic KV Routing"
resource: https://docs.nvidia.com/dynamo/v1.1.1/digest/flash-indexer.md
description: Findings from the retrieved public document.
source_sha256: b604289eb11911dfe409a50820cc6394c41c5dc28f946201304c51cbd435f341
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Flash Indexer reports how deeply each worker's cached prefix matches an inference request so the router can choose the worker with the longest match. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/flash-indexer.md)
- The positional indexer uses a concurrent map at each block position, allowing direct access to any position in constant time. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/flash-indexer.md)

## Extracted text segment 2

- The positional indexer jumps ahead by a fixed stride and scans the skipped positions when some workers stop matching to pinpoint where each dropped out. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/flash-indexer.md)
- The source reports that Flash Indexer sustained 170 million operations per second in its trace-replay benchmark, counting both KV events and match requests. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/flash-indexer.md)
