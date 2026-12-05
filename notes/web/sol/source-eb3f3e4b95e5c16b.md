---
type: document
title: "GitHub - bytedance/InfiniStore: KV cache store for distributed LLM inference · GitHub"
resource: https://github.com/bytedance/InfiniStore
description: Findings from the retrieved public document.
source_sha256: 32bd6a410e8c36d820e8b8616395e515db2906aa721557a24670573e070fea04
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In clusters with separate prefill and decoding nodes, InfiniStore transfers KV cache between the two node pools. [Primary source](https://github.com/bytedance/InfiniStore)
- In clusters where each node handles both prefill and decoding, InfiniStore adds a KV cache pool alongside GPU and local CPU caches. [Primary source](https://github.com/bytedance/InfiniStore)
