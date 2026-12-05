---
type: document
title: "Web fetch - OpenClaw"
resource: https://docs.openclaw.ai/tools/web-fetch
description: Findings from the retrieved public document.
source_sha256: b570ae1349b7bb2523fe50d6a27883caa483511a181660931110276f187dc103
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The documentation says web_fetch uses HTTP GET to retrieve HTML and extracts readable content as Markdown or plain text. [Primary source](https://docs.openclaw.ai/tools/web-fetch)
- The documentation says web_fetch runs Readability on a background worker so HTML parsing can proceed without blocking the Gateway. [Primary source](https://docs.openclaw.ai/tools/web-fetch)

## Extracted text segment 2

- OpenClaw caps response bodies before parsing and issues a warning when it truncates an oversized response. [Primary source](https://docs.openclaw.ai/tools/web-fetch)
- OpenClaw applies the same hostname deny list to web fetches and to remote media it downloads for channel messages. [Primary source](https://docs.openclaw.ai/tools/web-fetch)
