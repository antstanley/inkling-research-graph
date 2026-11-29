---
type: document
title: "OpenAI runtimes and Codex auth - OpenClaw"
resource: https://docs.openclaw.ai/providers/openai/runtimes
description: Findings from the retrieved public document.
source_sha256: 5d52dbff9ec7365a2e33b42b335a36a984e24d369c813856eecc3b107b5efe22
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- When the runtime policy is unset or automatic, OpenAI's route policy uses the effective endpoint and adapter to choose the implicit runtime. [Primary source](https://docs.openclaw.ai/providers/openai/runtimes)
- By default, ordinary OpenClaw sessions use an isolated agent home even when Codex is already signed in. [Primary source](https://docs.openclaw.ai/providers/openai/runtimes)
