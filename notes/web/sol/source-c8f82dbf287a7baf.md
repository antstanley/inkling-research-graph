---
type: document
title: "Modes, scope, and backend - OpenClaw"
resource: https://docs.openclaw.ai/gateway/sandboxing/modes-scope-and-backend
description: Findings from the retrieved public document.
source_sha256: ef5edb4d6b4451a996bab809f27cbb25a576dd4e0f0ff3b1e573a8843d4c98f8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A creator role that requires sandboxing takes precedence over the agent's configured sandbox mode for the lifetime of the session. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/modes-scope-and-backend)
- For non-shared sandboxes, the runtime identity includes the resolved agent workspace path, keeping sandbox state separate when co-hosted workspaces reuse agent or session keys. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/modes-scope-and-backend)
