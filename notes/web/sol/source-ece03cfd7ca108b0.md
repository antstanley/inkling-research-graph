---
type: document
title: "Frontend Media Decoding"
resource: https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization/frontend-media-decoding.md
description: Findings from the retrieved public document.
source_sha256: 81cce706d3b8d00db31664b5dda4ad6583ffb5a904c794b50a770de8eb2cda22
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA Dynamo’s Rust frontend decodes supported images and videos on a CPU worker pool and sends the resulting pixel buffers to the inference backend through NIXL. [Primary source](https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization/frontend-media-decoding.md)
- NVIDIA’s documentation reports that fetching, decoding, and preprocessing an uncached 10-second 720p video took 713.9 ms, or about 43% of the 1,670.5 ms time to first token. [Primary source](https://docs.nvidia.com/dynamo/dev/image-understanding/vlm-performance-optimization/frontend-media-decoding.md)
