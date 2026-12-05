---
type: document
title: "Telegram - OpenClaw"
resource: https://docs.openclaw.ai/channels/telegram
description: Findings from the retrieved public document.
source_sha256: 807ca9a756c17b82f34705948f9271e46f49ae285678f0812595fb99c33b5ed0
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw's Telegram integration uses long polling by default and offers webhook transport as an option. [Primary source](https://docs.openclaw.ai/channels/telegram)
- OpenClaw requires each Telegram account to have an agent owner it can resolve. If the owner is missing, OpenClaw blocks that account while other accounts continue running. [Primary source](https://docs.openclaw.ai/channels/telegram)
