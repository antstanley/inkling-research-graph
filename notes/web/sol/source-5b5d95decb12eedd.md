---
type: document
title: "Gateway architecture - OpenClaw"
resource: https://docs.openclaw.ai/concepts/architecture
description: Findings from the retrieved public document.
source_sha256: 80067aa7fc7db847df6925146a0957b00381e85cff882fc50188819b1f7f53e6
reading_scope: Extracted publisher prose
---

- One long-lived Gateway per host manages messaging across providers and is the only component that opens a WhatsApp session. [Primary source](https://docs.openclaw.ai/concepts/architecture)
- The Gateway validates incoming WebSocket frames against JSON Schema. [Primary source](https://docs.openclaw.ai/concepts/architecture)
- The Gateway uses one scheduler for registered maintenance and cron wakeups, with a single host timer for the next wake. [Primary source](https://docs.openclaw.ai/concepts/architecture)
