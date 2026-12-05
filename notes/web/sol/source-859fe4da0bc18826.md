---
type: document
title: "Text-to-Image"
resource: https://docs.nvidia.com/dynamo/dev/diffusion/text-to-image.md
description: Findings from the retrieved public document.
source_sha256: a0bed97b3f6c92f2ff506f73e984d5af4943080d0805650f413bfd930f0b9f48
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses a vLLM-Omni worker to generate images from text prompts. [Primary source](https://docs.nvidia.com/dynamo/dev/diffusion/text-to-image.md)
- Dynamo's vLLM-Omni image handler replaces transparency with white when encoding JPEG output. [Primary source](https://docs.nvidia.com/dynamo/dev/diffusion/text-to-image.md)
