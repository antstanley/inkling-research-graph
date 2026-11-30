---
type: document
title: "IRC - OpenClaw"
resource: https://docs.openclaw.ai/channels/irc
description: Findings from the retrieved public document.
source_sha256: 81d794b57c6884b66d88c9433e15398c81afd6895a34e75d4841c463bfdf56dc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw queues accepted IRC PRIVMSG messages before policy checks and agent dispatch so pending or retryable messages survive a Gateway restart. [Primary source](https://docs.openclaw.ai/channels/irc)
- OpenClaw controls which IRC channels it accepts messages from and separately controls which senders can trigger the bot. [Primary source](https://docs.openclaw.ai/channels/irc)
