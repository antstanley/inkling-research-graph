---
type: document
title: "docs.openclaw.ai"
resource: https://docs.openclaw.ai/tools/skills.md
description: Findings from the retrieved public document.
source_sha256: 46eb0bb8abd10c3aaad5af37171cef445047dfb1f5c6003d151de573cdf956df
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- OpenClaw loads bundled skills and local overrides, then filters them at load time based on the environment, configuration, and presence of required binaries. [Primary source](https://docs.openclaw.ai/tools/skills.md)
- Managed worktree sessions use their recorded source workspace for skill discovery. [Primary source](https://docs.openclaw.ai/tools/skills.md)

## Extracted text segment 2

- OpenClaw loads skills shipped by a plugin when that plugin is enabled. [Primary source](https://docs.openclaw.ai/tools/skills.md)
- OpenClaw applies each agent's skill allowlist when building prompts, discovering slash commands, syncing the sandbox, and taking skill snapshots. [Primary source](https://docs.openclaw.ai/tools/skills.md)

## Extracted text segment 3

- OpenClaw applies a skill's operating system filter to the local host and connected remote runtimes. A match on either can satisfy the filter. [Primary source](https://docs.openclaw.ai/tools/skills.md)
- OpenClaw rechecks skill prerequisites when a new session starts, so newly installed binaries in existing PATH directories can affect skill eligibility. [Primary source](https://docs.openclaw.ai/tools/skills.md)

## Extracted text segment 4

- The source says skill search uses an in-memory lexical index built from the prepared catalog. [Primary source](https://docs.openclaw.ai/tools/skills.md)
- The source says list and search results cap each description at 512 UTF-16 code units while preserving surrogate pairs. [Primary source](https://docs.openclaw.ai/tools/skills.md)
