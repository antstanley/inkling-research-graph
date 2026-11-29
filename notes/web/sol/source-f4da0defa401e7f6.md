---
type: document
title: "Slash commands - OpenClaw"
resource: https://docs.openclaw.ai/tools/slash-commands
description: Findings from the retrieved public document.
source_sha256: 054dfe8e82139983ee7256879f9c3349b8fe87700ae585c732c9df9d71d65f4c
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Gateway recognizes text slash commands, directives, and inline shortcuts only when the sender’s text begins with a slash, allowing for leading whitespace and channel-owned bot addressing. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- The Gateway removes recognized inline directives before model processing and preserves the spacing and line endings of the remaining task text. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- The Gateway’s per-provider command allowlist governs command and directive authorization when configured, with an exception for Gateway clients admitted with operator.admin. [Primary source](https://docs.openclaw.ai/tools/slash-commands)

## Extracted text segment 2

- OpenClaw’s HTML session export retains hidden messages in the file and its JSONL download, even though the conversation cards omit them. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- OpenClaw’s session-scoped model selection changes the model for the current session while preserving configured defaults. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- OpenClaw routes skill commands through the model by default. A skill can declare direct dispatch to a tool. [Primary source](https://docs.openclaw.ai/tools/slash-commands)

## Extracted text segment 3

- The owner-only /loop command schedules recurring work in the current conversation. With no interval, it checks more frequently during activity and backs off toward an hour when quiet. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- By default, /model changes the current session. Explicit flags can also request an agent or global default update, which requires owner or admin authority. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- The /config command validates changes before writing them, and accepted updates persist across restarts. [Primary source](https://docs.openclaw.ai/tools/slash-commands)

## Extracted text segment 4

- Skills can register their own slash commands, and configuration settings control how slash commands are resolved and gated. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- BTW lets users ask side questions while preserving the session context. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
- The /steer command lets users guide the agent during a run. [Primary source](https://docs.openclaw.ai/tools/slash-commands)
