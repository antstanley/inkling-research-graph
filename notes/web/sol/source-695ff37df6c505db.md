---
type: document
title: "What gets sandboxed - OpenClaw"
resource: https://docs.openclaw.ai/gateway/sandboxing/what-gets-sandboxed
description: Findings from the retrieved public document.
source_sha256: 678d00a7b1ccc2df3e0f48be4846762eb49f1bc04bad61259e581823ea68934e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw's sandbox supports directory listing without granting shell access. It returns complete, JSON-quoted names and provides a cursor when more results are available. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/what-gets-sandboxed)
- OpenClaw runs the Gateway process on the host while sandboxing eligible tool calls. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/what-gets-sandboxed)
