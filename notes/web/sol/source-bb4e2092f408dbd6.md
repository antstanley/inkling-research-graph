---
type: document
title: "Router Guide"
resource: https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-aware-routing.md
description: Findings from the retrieved public document.
source_sha256: 65a45862de305d1041134511c8ba8eb12bef411f72a25dbf4e45801e837722dc
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo KV Router weighs decoding and prefill costs across workers and uses KV cache overlap to reduce redundant computation. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-aware-routing.md)
- Device-aware weighted routing chooses the CPU or non-CPU group with the lower capacity-normalized load, then selects its least-loaded worker. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-aware-routing.md)

## Extracted text segment 2

- In aggregated serving, workers share a single pool and each handles both prefill and decode in the same process. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-aware-routing.md)
- The router automatically activates disaggregated serving when prefill workers register alongside decode workers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/user-guides/kv-cache-aware-routing.md)
