---
type: document
title: "Exec approvals - OpenClaw"
resource: https://docs.openclaw.ai/tools/exec-approvals
description: Findings from the retrieved public document.
source_sha256: 1b0e7f6b1cac35eb8c97272285cc0099287aad18baf6d28dcd435463fef85c82
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- OpenClaw enforces exec approvals on the host that runs the command, whether it is a Gateway or a node. [Primary source](https://docs.openclaw.ai/tools/exec-approvals)
- OpenClaw rejects an approval policy save if the submitted hash no longer matches the stored policy. [Primary source](https://docs.openclaw.ai/tools/exec-approvals)

## Extracted text segment 2

- OpenClaw blocks execution by default when an approval prompt is required and the interface is unreachable or the prompt times out. [Primary source](https://docs.openclaw.ai/tools/exec-approvals)
- OpenClaw binds generated always-allow entries to the exact command arguments and the working directory used when approval was granted. [Primary source](https://docs.openclaw.ai/tools/exec-approvals)

## Extracted text segment 3

- OpenClaw scopes durable MCP tool grants to a specific agent, configured server name, and tool name. [Primary source](https://docs.openclaw.ai/tools/exec-approvals)
- A substantive change to an automation job invalidates its standing grant and requires a new approval prompt. [Primary source](https://docs.openclaw.ai/tools/exec-approvals)

## Extracted text segment 4

- When OpenClaw can deliver an approval request, ordinary agent runs wait for the decision and receive the execution result in the same turn. [Primary source](https://docs.openclaw.ai/tools/exec-approvals)
- OpenClaw uses per-agent allowlists to keep approvals scoped to the agent that received them. [Primary source](https://docs.openclaw.ai/tools/exec-approvals)
