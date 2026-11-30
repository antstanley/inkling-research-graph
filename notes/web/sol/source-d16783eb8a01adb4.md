---
type: document
title: "Multi-agent routing - OpenClaw"
resource: https://docs.openclaw.ai/concepts/multi-agent
description: Findings from the retrieved public document.
source_sha256: 2b555098a4587ca9e5beacf54c62164ea039e007090f24905a3fdf8df345f17b
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- OpenClaw supports running multiple agents in a single Gateway process, each with a separate workspace, state directory, and SQLite-backed session history. [Primary source](https://docs.openclaw.ai/concepts/multi-agent)
- OpenClaw uses bindings to associate channel accounts with agents and route incoming messages to the assigned agent. [Primary source](https://docs.openclaw.ai/concepts/multi-agent)

## Extracted text segment 2

- When multiple routing bindings match at the same priority tier, OpenClaw uses the earliest one in configuration order. [Primary source](https://docs.openclaw.ai/concepts/multi-agent)
- OpenClaw uses accountId to distinguish individual logins on channels that support multiple accounts. [Primary source](https://docs.openclaw.ai/concepts/multi-agent)

## Extracted text segment 3

- OpenClaw supports separate sandbox settings and tool permissions for each agent. [Primary source](https://docs.openclaw.ai/concepts/multi-agent)
- Elevated commands require both the global and per-agent permission checks to allow the sender. [Primary source](https://docs.openclaw.ai/concepts/multi-agent)
