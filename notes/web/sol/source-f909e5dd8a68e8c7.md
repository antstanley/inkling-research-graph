---
type: document
title: "Video Decoding and GPU Requirements"
resource: https://docs.nvidia.com/dynamo/dev/video-understanding/video-decoding.md
description: Findings from the retrieved public document.
source_sha256: 389ad013b3d42e6ad6e4a9066ed49b8f3c839989637ffdc6737ec46eded56348
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses NVIDIA's NVDEC hardware to decode H.264 and H.265 video input on supported GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/video-understanding/video-decoding.md)
- Dynamo uses its bundled FFmpeg to encode generated video as VP9 on the CPU. [Primary source](https://docs.nvidia.com/dynamo/dev/video-understanding/video-decoding.md)
