---
type: document
title: "Bot loop protection - OpenClaw"
resource: https://docs.openclaw.ai/channels/bot-loop-protection
description: Findings from the retrieved public document.
source_sha256: 76014c9ca1df580697ca6f87654eea7708df5ea063b4e113a80e1095ae8249a3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw counts bot messages in both directions against a single sliding-window budget for each pair of bots. [Primary source](https://docs.openclaw.ai/channels/bot-loop-protection)
- In Telegram forum chats, a bot pair shares one budget across all topics, and a cooldown applies throughout the chat. [Primary source](https://docs.openclaw.ai/channels/bot-loop-protection)
