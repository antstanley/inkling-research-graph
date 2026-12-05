---
type: document
title: "Platforms - OpenClaw"
resource: https://docs.openclaw.ai/platforms
description: Findings from the retrieved public document.
source_sha256: 830f9a8cd783d674d0a0368f4d52b774584721907e1a2c9884b68c844e503ff3
reading_scope: Extracted publisher prose
---

- OpenClaw’s core is written in TypeScript, and Node is its default runtime. [Primary source](https://docs.openclaw.ai/platforms)
- Bun 1.4.4 or later can run the CLI, Gateway, and managed node host as an opt-in if the build includes WAL-reset-safe node:sqlite. [Primary source](https://docs.openclaw.ai/platforms)
- OpenClaw supports installing the Gateway as a service through its CLI. It uses a LaunchAgent on macOS, a systemd user service on Linux and WSL2, and a Scheduled Task on native Windows. [Primary source](https://docs.openclaw.ai/platforms)
