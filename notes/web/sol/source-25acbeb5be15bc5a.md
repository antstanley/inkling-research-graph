---
type: document
title: "Code execution - OpenClaw"
resource: https://docs.openclaw.ai/tools/code-execution
description: Findings from the retrieved public document.
source_sha256: 4738b8951bdf51f58122e42b1f9a1526cc9977fb2a1ffb72314fb4457ce05785
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The bundled xAI plugin runs Python analysis in a remote sandbox through xAI’s Responses API. [Primary source](https://docs.openclaw.ai/tools/code-execution)
- Each code_execution call starts fresh because the tool does not carry state between calls. [Primary source](https://docs.openclaw.ai/tools/code-execution)
