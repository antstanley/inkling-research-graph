---
type: document
title: "AIBrix v0.7.0 Release: Management Console, Self-Hosted Batch, KV-Centric Disaggregation, and a Highly-Available Gateway | AIBrix Blogs"
resource: https://aibrix.github.io/posts/2026-06-16-v0.7.0-release/
description: Findings from the retrieved public document.
source_sha256: 8fb0efbf5f8ec8019a3634e22866d7cee7dcc5ed4d678d818ce0526d9b2af645
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- AIBrix v0.7.0 uses a shared KV-cache data plane for prefill-to-decode transfers and for offloading and reusing cached data across requests. [Primary source](https://aibrix.github.io/posts/2026-06-16-v0.7.0-release/)
- AIBrix reports that its KV-cache-centric prefill/decode approach can cut time to first token by about 30% under representative workloads. [Primary source](https://aibrix.github.io/posts/2026-06-16-v0.7.0-release/)

## Extracted text segment 2

- AIBrix v0.7.0 lets operators combine routing strategies by weighting their normalized scores and selecting the pod with the highest total. [Primary source](https://aibrix.github.io/posts/2026-06-16-v0.7.0-release/)
- AIBrix v0.7.0 uses Redis to share routing state across gateway replicas, synchronizing prefix-cache information and collecting running-request counts across the fleet. [Primary source](https://aibrix.github.io/posts/2026-06-16-v0.7.0-release/)
