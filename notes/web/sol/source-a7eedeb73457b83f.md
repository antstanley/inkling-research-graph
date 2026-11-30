---
type: document
title: "KVBM Guide"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/kv-cache-offloading.md
description: Findings from the retrieved public document.
source_sha256: 0557b02af797505fd4ff608b3abdc7fbf551c1cc8276d2a42e6072893fb0d543
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s KV Block Manager allocates memory for inference KV blocks and manages their sharing across distributed systems. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/kv-cache-offloading.md)
- In disaggregated serving, prefill and decode run on separate workers, and KVBM offloads the KV cache on the prefill worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/kv-cache-offloading.md)

## Extracted text segment 2

- The Dynamo guide suggests disabling direct disk I/O when KVBM encounters a write-all error or EINVAL. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/kv-cache-offloading.md)
- The local development workflow rebuilds and reinstalls the KVBM Python wheel inside the Dynamo container after Rust or Python code changes. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/user-guides/kv-cache-offloading.md)
