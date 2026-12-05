---
type: document
title: "Building provider plugins - OpenClaw"
resource: https://docs.openclaw.ai/plugins/sdk-provider-plugins
description: Findings from the retrieved public document.
source_sha256: 37efc6b17293477f0f25e9022120f3def021324f545156f695b8e094f2b969bb
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Provider plugins add a language model provider to OpenClaw and support model catalogs, API key authentication, and dynamic model resolution. [Primary source](https://docs.openclaw.ai/plugins/sdk-provider-plugins)
- OpenClaw can discover newly available vendor models without a new OpenClaw release by listing models directly through the vendor's API. [Primary source](https://docs.openclaw.ai/plugins/sdk-provider-plugins)

## Extracted text segment 2

- OpenClaw’s postJsonResponse helper checks the HTTP status, reads JSON within configured limits, and releases the transport before returning or throwing. [Primary source](https://docs.openclaw.ai/plugins/sdk-provider-plugins)
- A single OpenClaw provider plugin can offer text inference alongside capabilities such as embeddings, speech, image generation, and web search. [Primary source](https://docs.openclaw.ai/plugins/sdk-provider-plugins)

## Extracted text segment 3

- The source says OpenClaw runs up to four catalog hooks per phase in parallel, then merges results in provider label order. [Primary source](https://docs.openclaw.ai/plugins/sdk-provider-plugins)
- Native search plugins and ClawRouter share codecs that build provider-specific requests and preserve untrusted-content markings and result metadata. [Primary source](https://docs.openclaw.ai/plugins/sdk-provider-plugins)
