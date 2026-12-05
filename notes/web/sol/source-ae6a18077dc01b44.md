---
type: document
title: "FAQ: models and auth - OpenClaw"
resource: https://docs.openclaw.ai/help/faq-models
description: Findings from the retrieved public document.
source_sha256: 281c2d1f0d1cea6c25cdf0521f46ef9af78a8f08e449d5ddf31b75126f26735f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When a model reference omits the provider, OpenClaw checks aliases before looking for a unique match among configured providers. [Primary source](https://docs.openclaw.ai/help/faq-models)
- OpenClaw failover first rotates authentication profiles within the same provider, then falls back to the next configured model. [Primary source](https://docs.openclaw.ai/help/faq-models)

## Extracted text segment 2

- OpenClaw stores named, provider-specific authentication profiles in SQLite. [Primary source](https://docs.openclaw.ai/help/faq-models)
- OpenClaw can try Google Gemini during fallback when Gemini is configured as a fallback model. [Primary source](https://docs.openclaw.ai/help/faq-models)
