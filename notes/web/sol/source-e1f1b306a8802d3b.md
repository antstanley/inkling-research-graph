---
type: document
title: "KVBM Guide"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/components/kvbm/kvbm-guide.md
description: Findings from the retrieved public document.
source_sha256: 0557b02af797505fd4ff608b3abdc7fbf551c1cc8276d2a42e6072893fb0d543
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- In disaggregated serving, prefill and decode run on separate workers, and KVBM offloads the KV cache on the prefill worker. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/kvbm/kvbm-guide.md)
- When disk offloading is enabled, KVBM filters writes by default to extend SSD lifespan, moving KV blocks from CPU memory to disk only if their frequency score is at least two. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/kvbm/kvbm-guide.md)

## Extracted text segment 2

- The source suggests disabling direct disk I/O when a write-all error or EINVAL occurs. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/kvbm/kvbm-guide.md)
- The local development instructions cover rebuilding KVBM bindings inside the Dynamo container after Rust or Python code changes. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/kvbm/kvbm-guide.md)
