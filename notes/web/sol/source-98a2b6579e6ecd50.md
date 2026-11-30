---
type: document
title: "Offload KV Cache Locally"
resource: https://docs.nvidia.com/dynamo/dev/cli/kv-cache-offloading/overview.md
description: Findings from the retrieved public document.
source_sha256: 6bb93ffe231f3ea9ea4ceef84f88bfa0401c051840fec98a939c7388a0177be3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- KV cache offloading moves reusable key-value blocks out of GPU memory and into host memory or storage. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/kv-cache-offloading/overview.md)
- The Dynamo tutorial presents LMCache, FlexKV, and HiCache as alternative offloading backends and uses one backend per worker. [Primary source](https://docs.nvidia.com/dynamo/dev/cli/kv-cache-offloading/overview.md)
