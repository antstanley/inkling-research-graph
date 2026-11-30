---
type: document
title: "Qwen3-32B"
resource: https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b.md
description: Findings from the retrieved public document.
source_sha256: 095e8381e465feba3d5038e6fa0337ff4bdc2818d9b80b4edf4367dff4edff3a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Qwen3-32B recipe uses 16 H200 GPUs, separates prefill from decoding, and uses KV-aware routing to reuse long prefixes shared by multi-turn requests. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b.md)
- The source reports that the benchmark replays 12,031 Mooncake conversation requests on a fixed schedule, using the trace to set throughput while measuring latency. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/qwen3-32b.md)
