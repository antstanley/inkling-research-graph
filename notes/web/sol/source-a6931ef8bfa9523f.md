---
type: document
title: "Multimodal KV Routing"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/multimodal/multimodal-kv-routing.md
description: Findings from the retrieved public document.
source_sha256: a081259f0ab5755a46b6c1823337687bdbe166b8ed521cdcdd841b716152ffd6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo includes per-request image hashes in block metadata so its KV router can account for image embedding blocks when selecting the worker with the most cache overlap. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/multimodal/multimodal-kv-routing.md)
- With vLLM backends, the frontend sends preprocessed image data to the selected worker so the worker can skip running the image processor. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/multimodal/multimodal-kv-routing.md)
