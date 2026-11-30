---
type: document
title: "Image generation - OpenClaw"
resource: https://docs.openclaw.ai/tools/image-generation
description: Findings from the retrieved public document.
source_sha256: 55b0f966caae35007ca41761e21f98f20c03cb14912bd4985f6a6dc5c014493a
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- In chat sessions, OpenClaw returns an image generation task ID immediately and wakes the agent when the provider finishes. [Primary source](https://docs.openclaw.ai/tools/image-generation)
- OpenClaw’s optional review mode holds generated images in a durable queue so the agent can inspect them before approving delivery. [Primary source](https://docs.openclaw.ai/tools/image-generation)

## Extracted text segment 2

- OpenClaw can map a requested size, aspect ratio, or resolution to the nearest option supported by a fallback provider. [Primary source](https://docs.openclaw.ai/tools/image-generation)
- OpenClaw reads the generated image bytes to determine the output dimensions and file format. [Primary source](https://docs.openclaw.ai/tools/image-generation)

## Extracted text segment 3

- OpenClaw returns generated images as attachments it manages. [Primary source](https://docs.openclaw.ai/tools/image-generation)
- The OpenAI Images API and the ChatGPT/Codex OAuth Responses backend both accept the image moderation hint. [Primary source](https://docs.openclaw.ai/tools/image-generation)
