---
type: document
title: "Slash commands - OpenClaw"
resource: https://docs.openclaw.ai/tools/slash-commands
description: Findings from the retrieved public document.
source_sha256: 054dfe8e82139983ee7256879f9c3349b8fe87700ae585c732c9df9d71d65f4c
reading_scope: Selected publisher passages
---

- The Gateway recognizes slash commands and directives at the start of sender text, allowing leading whitespace and channel-owned bot addressing. Slash commands mentioned in ordinary prose stay unchanged. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- Recognized inline directives are removed before the model receives the task, while the remaining spacing and line endings are preserved. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- OpenClaw can fork a conversation into an independent session. In a supported Telegram forum topic, the fork creates a sibling topic in the same supergroup. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
