---
type: document
title: "Hooks"
resource: https://aistudio.google.com/docs/agent-hooks.md
description: Findings from the retrieved public document.
source_sha256: 1af26025c372e303becb08e555a62e7eb3cb74e6d76c562b37d9815518589e55
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Hooks can run custom scripts or send HTTP requests before or after an agent executes code or modifies files in its remote sandbox. [Primary source](https://aistudio.google.com/docs/agent-hooks.md)
- When a pre-execution hook denies a command, the runtime skips the tool call and gives the agent the rejection reason in its current turn. [Primary source](https://aistudio.google.com/docs/agent-hooks.md)

## Extracted text segment 2

- The transparent egress proxy handles outbound HTTP hook requests from the sandbox. [Primary source](https://aistudio.google.com/docs/agent-hooks.md)
- When a pre-tool hook denies a request, the runtime immediately cancels the pending tool call. [Primary source](https://aistudio.google.com/docs/agent-hooks.md)

## Extracted text segment 3

- The audit logging example sends real-time events to an external monitoring server when sandbox files are read or modified. [Primary source](https://aistudio.google.com/docs/agent-hooks.md)
- Sandbox hooks cover built-in code execution and filesystem operations. [Primary source](https://aistudio.google.com/docs/agent-hooks.md)
