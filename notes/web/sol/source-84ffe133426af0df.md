---
type: document
title: "Multimodal KV Routing"
resource: https://docs.nvidia.com/dynamo/v1.0.2/user-guides/multimodal/multimodal-kv-routing.md
description: Findings from the retrieved public document.
source_sha256: dcf74e54da262859f75eddce8d23e5a8d498884de9e52f3e22ca7c00b102d537
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s multimodal router hashes each image and adds the hash to per-block metadata so backend selection can account for cached image embedding blocks. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/multimodal/multimodal-kv-routing.md)
- The documentation reports that when requests reuse an image, the selected worker has more cached blocks, reducing prefill latency. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/user-guides/multimodal/multimodal-kv-routing.md)
