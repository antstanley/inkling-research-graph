---
type: document
title: "MCP Tasks Conformance - MCPJam Inspector"
resource: https://docs.mcpjam.com/cli/tasks-conformance
description: Findings from the retrieved public document.
source_sha256: 32a53e11d6fc45f618dd2ecaf42a3a0b92a627de4f5c33b95abdba345bbfec91
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The MCP Tasks conformance command creates and polls a real task, so it requires a persistent connection. [Primary source](https://docs.mcpjam.com/cli/tasks-conformance)
- A completed extension task returns its result inline through tasks/get, while a legacy task exposes its result through tasks/result. [Primary source](https://docs.mcpjam.com/cli/tasks-conformance)
