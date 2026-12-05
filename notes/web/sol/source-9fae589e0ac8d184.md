---
type: document
title: "BTW side questions - OpenClaw"
resource: https://docs.openclaw.ai/tools/btw
description: Findings from the retrieved public document.
source_sha256: 1e326ea8221828116d2d58d43b929f37ef8afe40ae53ebf71a814400e35ebfd4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw's /btw uses the current session as context for a one-shot question and keeps the exchange out of conversation history. [Primary source](https://docs.openclaw.ai/tools/btw)
- Control UI Side chat uses a persistent, read-only RPC thread for side questions. [Primary source](https://docs.openclaw.ai/tools/btw)
