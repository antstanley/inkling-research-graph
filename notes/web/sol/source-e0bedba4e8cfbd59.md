---
type: document
title: "Prompt injection - OpenClaw"
resource: https://docs.openclaw.ai/gateway/security/prompt-injection
description: Findings from the retrieved public document.
source_sha256: 7e1e947af027b0a07fa8c54737483da5b8475d6cfe38e5adbd5b0e251c4135cd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The source reports prompt-injection success rates of 0.5% for Claude Opus 4.5 and 8.5% for Gemini 2.5 Pro in a benchmark that counted harmful actions only when the agent also concealed them from the user. [Primary source](https://docs.openclaw.ai/gateway/security/prompt-injection)
- OpenClaw’s final model request hook lets a trusted plugin rewrite an outgoing request or block it before it reaches the model provider. [Primary source](https://docs.openclaw.ai/gateway/security/prompt-injection)
