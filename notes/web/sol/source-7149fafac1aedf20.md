---
type: document
title: "Agent runtime architecture - OpenClaw"
resource: https://docs.openclaw.ai/agent-runtime-architecture
description: Findings from the retrieved public document.
source_sha256: d4f4a5b78e30afb62099a8c1b4df6cccfc3a071838e51bc47899ae024cb06945
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw creates a new streaming update envelope for each later text delta so listeners can retain earlier text snapshots. [Primary source](https://docs.openclaw.ai/agent-runtime-architecture)
- Each prepared model runtime generation groups the discovered authentication template, model registry, and projected model catalog into a single atomic snapshot. [Primary source](https://docs.openclaw.ai/agent-runtime-architecture)
