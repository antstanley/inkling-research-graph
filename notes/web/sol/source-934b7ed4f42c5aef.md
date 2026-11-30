---
type: document
title: "KVBM Guide"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/kv-cache-offloading.md
description: Findings from the retrieved public document.
source_sha256: 777dd0134b32039ef9c38b5ddc57f3d488c6f3c44de1536f1f31a9142dd6c733
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s KV Block Manager allocates memory, manages KV blocks, and shares them remotely for distributed inference. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/kv-cache-offloading.md)
- KVBM enables KV cache offloading on the prefill worker when prefill and decoding run on separate workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/kv-cache-offloading.md)

## Extracted text segment 2

- The source identifies disk zero-fill fallback as a solution for KVBM disk writes. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/kv-cache-offloading.md)
- The source describes a local KVBM build workflow inside the Dynamo container for Rust or Python code changes. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/kv-cache-offloading.md)
