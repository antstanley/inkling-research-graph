---
type: document
title: "Multimodal KV Routing"
resource: https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization/multimodal-kv-routing.md
description: Findings from the retrieved public document.
source_sha256: 216c52e80d96f4b0aeb5627f1209d1b0fcd7d37b5a9b82d0e4b3bc3ca1187251
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo weighs each worker's cache overlap for repeated media against its projected prefill and decode load. [Primary source](https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization/multimodal-kv-routing.md)
- Dynamo hashes the exact HTTP image URL by default, including its query string. With frontend decoding enabled, it hashes the decoded image content so identical content can share an identity across URLs. [Primary source](https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization/multimodal-kv-routing.md)
