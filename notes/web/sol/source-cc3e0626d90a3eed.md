---
type: document
title: "Skills - MCPJam Inspector"
resource: https://docs.mcpjam.com/inspector/skills
description: Findings from the retrieved public document.
source_sha256: c21e411bad81c847f5bb4ac93ed8b580e6a73bb939bd735af502ce6f0e71145b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- MCPJam puts skill names and short descriptions in the model’s system prompt, and the model loads full instructions as needed. [Primary source](https://docs.mcpjam.com/inspector/skills)
- Before passing server-provided skill files to the model, MCPJam checks each file’s digest against the manifest and verifies its byte length when supplied. [Primary source](https://docs.mcpjam.com/inspector/skills)
