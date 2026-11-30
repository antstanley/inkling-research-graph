---
type: document
title: "Pool Relay Concepts"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/multi-dc-kv-routing.md
description: Findings from the retrieved public document.
source_sha256: a1f4d4f7585a85552cf9aa23d7b440dca361376b1a36caa2835cc534b783c789
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA Dynamo's experimental Pool Relay publishes a Cuckoo filter for each pool while keeping exact cache block ownership local. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/multi-dc-kv-routing.md)
- Consumers rebuild a pool's Cuckoo filter from a full snapshot followed by a continuous sequence of updates. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/multi-dc-kv-routing.md)
