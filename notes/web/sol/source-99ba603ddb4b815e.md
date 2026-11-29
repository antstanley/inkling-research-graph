---
type: document
title: "Everything You Want to Know about KV Cache Transfer Engine"
resource: https://uccl-project.github.io/posts/kv-transfer-engine/
description: Findings from the retrieved public document.
source_sha256: b896ad43e45a1ba5e8719c4444340c113c41056dd1f97182e84170977d316967
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In disaggregated LLM serving, the prefill GPU node typically sends its KV cache to a separate decode GPU node over RDMA. [Primary source](https://uccl-project.github.io/posts/kv-transfer-engine/)
- The UCCL Team reports that NIXL and UCCL P2P achieved the highest throughput for almost all tested message sizes. [Primary source](https://uccl-project.github.io/posts/kv-transfer-engine/)
