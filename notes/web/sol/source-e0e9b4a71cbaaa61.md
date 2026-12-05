---
type: document
title: "GPU Sharing"
resource: https://docs.nvidia.com/dynamo/dev/gpu-sharing.md
description: Findings from the retrieved public document.
source_sha256: 2d318c046c56623a8551db0082feaff949d83e12ec12fa6c560ae3331d07ecbf
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- In the tested GPU fractions configuration, each model gets half the GPU memory and an MPS compute cap of half the GPU's streaming multiprocessors. [Primary source](https://docs.nvidia.com/dynamo/dev/gpu-sharing.md)
- Dynamo's experimental benchmark reports that GPU fractions retained 63.5% of dedicated GPU throughput at two resident requests per GPU and 87.9% at 32. [Primary source](https://docs.nvidia.com/dynamo/dev/gpu-sharing.md)

## Extracted text segment 2

- The source reports HAMi at 80.1% to 90.8% of Vanilla across the six tested concurrency levels. [Primary source](https://docs.nvidia.com/dynamo/dev/gpu-sharing.md)
- The source reports that Fractions reached 99.2% of Vanilla at 32 concurrent requests per model. [Primary source](https://docs.nvidia.com/dynamo/dev/gpu-sharing.md)
