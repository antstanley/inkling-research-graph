---
type: document
title: "setupCommand (one-time container setup) - OpenClaw"
resource: https://docs.openclaw.ai/gateway/sandboxing/setup-command
description: Findings from the retrieved public document.
source_sha256: 9b897dc1c1875fe94e2180debd0edcc3826931012d42403c2774ed309c33552d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw runs setupCommand once after creating a sandbox container. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/setup-command)
- If access is revoked before setup finishes, OpenClaw keeps the container and its saved data for inspection and rejects the incomplete container on later requests. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/setup-command)
