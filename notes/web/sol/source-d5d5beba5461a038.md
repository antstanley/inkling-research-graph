---
type: document
title: "Flash Indexer: A Story of Inter-Galactic KV Routing"
resource: https://docs.nvidia.com/dynamo/v1.1.0/blog/flash-indexer.md
description: Findings from the retrieved public document.
source_sha256: 31a7611ad9593de30414edbfcca87da402b8396bf2c070c0ac0c0468c52ef3c2
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's Flash Indexer tracks cached KV blocks across inference workers and scores workers by cached prefix depth to guide request routing. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/blog/flash-indexer.md)
- In the concurrent radix tree design, all cache events for a given worker go to the same thread, preserving their processing order. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/blog/flash-indexer.md)

## Extracted text segment 2

- At each position, the index uses a concurrent map keyed by local hash to retrieve sequence entries. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/blog/flash-indexer.md)
- The source reports that Flash Indexer sustained 170 million operations per second, compared with 4 million for the radix tree shipped in Dynamo v0.1.0. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/blog/flash-indexer.md)
