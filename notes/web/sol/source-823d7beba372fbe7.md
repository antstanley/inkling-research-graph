---
type: document
title: "Text-to-Video"
resource: https://docs.nvidia.com/dynamo/dev/diffusion/text-to-video.md
description: Findings from the retrieved public document.
source_sha256: 21acc67209df20cbfd897c0b3e0b20ad09b6a16a758ffa95bbf526214cf56f72
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The FastVideo worker on Dynamo returns a complete MP4 for each generation request. [Primary source](https://docs.nvidia.com/dynamo/dev/diffusion/text-to-video.md)
- LTX-2 models can generate audio alongside video in the same generation request. [Primary source](https://docs.nvidia.com/dynamo/dev/diffusion/text-to-video.md)

## Extracted text segment 2

- The FastVideo worker checks GPU compute capability at startup and stops if the selected attention backend is incompatible with the detected GPU. [Primary source](https://docs.nvidia.com/dynamo/dev/diffusion/text-to-video.md)
- The MiniMax-H3 qualification requests a 10-second clip and checks for non-empty H.264 video at 24 FPS and non-silent 32-kHz stereo AAC audio. [Primary source](https://docs.nvidia.com/dynamo/dev/diffusion/text-to-video.md)

## Extracted text segment 3

- The video generation endpoint accepts NVIDIA-specific request options through the nvext field. [Primary source](https://docs.nvidia.com/dynamo/dev/diffusion/text-to-video.md)
- SGLang video generation workers turn text prompts into videos using DiffGenerator and frame-to-video encoding. [Primary source](https://docs.nvidia.com/dynamo/dev/diffusion/text-to-video.md)
