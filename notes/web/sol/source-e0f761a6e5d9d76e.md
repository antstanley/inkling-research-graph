---
type: document
title: "Multimodal KV Routing"
resource: https://docs.nvidia.com/dynamo/v1.0.1/user-guides/multimodal/multimodal-kv-routing.md
description: Findings from the retrieved public document.
source_sha256: e8bc2c2e75293eaa73b84d75a565dd85a5fa82675e04a16f1b4c9bedc59a0aa3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s multimodal router adds image hashes to per-block routing metadata so it can account for image content when selecting the backend with the highest KV cache overlap. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/multimodal/multimodal-kv-routing.md)
- The Dynamo documentation reports that repeated requests with the same image yield more cached blocks on the selected worker and reduce prefill latency. [Primary source](https://docs.nvidia.com/dynamo/v1.0.1/user-guides/multimodal/multimodal-kv-routing.md)
