---
type: document
title: "Ollama advanced configuration - OpenClaw"
resource: https://docs.openclaw.ai/providers/ollama/advanced
description: Findings from the retrieved public document.
source_sha256: a124510b1c6b7277763b7f3393026b63568de4ff880e82ca094da238ced77ef9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Native Ollama requests place session details in the first user message so equivalent subagent launches can reuse the cached system and tool prefix. [Primary source](https://docs.openclaw.ai/providers/ollama/advanced)
- For auto-discovered Ollama models, OpenClaw uses the context window reported by the model metadata endpoint, including larger values from custom Modelfiles. [Primary source](https://docs.openclaw.ai/providers/ollama/advanced)

## Extracted text segment 2

- Ollama’s default native API supports streaming and tool calling in the same request. [Primary source](https://docs.openclaw.ai/providers/ollama/advanced)
- Native Ollama and ordinary Chat Completions preserve model text already displayed during streaming when later tool calls or reasoning occur. [Primary source](https://docs.openclaw.ai/providers/ollama/advanced)
