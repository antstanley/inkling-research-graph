---
type: document
title: "QQ bot - OpenClaw"
resource: https://docs.openclaw.ai/channels/qqbot
description: Findings from the retrieved public document.
source_sha256: 0ef26b269302a8a1c20fc17af4bec66b40a7875603e81f3d648e0c0fa218f2d0
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The QQ Bot plugin connects OpenClaw to QQ through the official QQ Bot API's WebSocket gateway. [Primary source](https://docs.openclaw.ai/channels/qqbot)
- OpenClaw saves inbound QQ events before advancing the gateway resume sequence, so pending and retryable turns survive a gateway restart. [Primary source](https://docs.openclaw.ai/channels/qqbot)

## Extracted text segment 2

- When a peer's inbound queue fills up, the gateway drops bot-authored messages before human-authored messages. [Primary source](https://docs.openclaw.ai/channels/qqbot)
- QQ may block proactive messages from a bot when the recipient has not interacted recently. [Primary source](https://docs.openclaw.ai/channels/qqbot)
