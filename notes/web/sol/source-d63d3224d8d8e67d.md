---
type: document
title: "Flash Indexer: A Story of Inter-Galactic KV Routing"
resource: https://docs.nvidia.com/dynamo/dev/digest/flash-indexer.md
description: Findings from the retrieved public document.
source_sha256: 9f7071e1c6d0b6ddc46f0a3f7a4598a2c085b34cd1af54be1f96bd50b6c6d580
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s Flash Indexer helps route inference requests to the worker with the longest matching cached prefix. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/flash-indexer.md)
- The source reports that the Flash Indexer tracks cached KV blocks across inference workers at 170 million operations per second. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/flash-indexer.md)

## Extracted text segment 2

- The positional indexer jumps between fixed-stride checkpoints and scans the skipped range when some workers stop matching to locate where each match ended. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/flash-indexer.md)
- The source reports that Flash Indexer sustained 170 million operations per second in trace-replay benchmarks, counting events and requests together. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/flash-indexer.md)
