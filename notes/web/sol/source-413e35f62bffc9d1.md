---
type: document
title: "Codex harness starts a new thread on every change of turn origin (Control UI / CLI / subagent completion), dropping earlier tool results - Troubleshooting - OpenClaw Community"
resource: https://community.openclaw.ai/t/codex-harness-starts-a-new-thread-on-every-change-of-turn-origin-control-ui-cli-subagent-completion-dropping-earlier-tool-results/541
description: Findings from the retrieved public document.
source_sha256: 167f90adb134c199535c8880ecd56df1bba3f1d48698fc12576542299e11c4d4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The reporter observed that the OpenClaw Codex harness started a new native thread whenever the turn origin switched among the CLI, Control UI and subagent completion. [Primary source](https://community.openclaw.ai/t/codex-harness-starts-a-new-thread-on-every-change-of-turn-origin-control-ui-cli-subagent-completion-dropping-earlier-tool-results/541)
- The reporter found that a new thread carried forward recent chat text while dropping earlier tool results, including workflow rules the agent had read. [Primary source](https://community.openclaw.ai/t/codex-harness-starts-a-new-thread-on-every-change-of-turn-origin-control-ui-cli-subagent-completion-dropping-earlier-tool-results/541)
