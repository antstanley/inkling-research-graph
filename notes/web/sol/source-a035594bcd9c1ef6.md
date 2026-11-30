---
type: document
title: "Versioned state, guarded upgrades - OpenClaw"
resource: https://docs.openclaw.ai/start/why-openclaw/versioned-state-guarded-upgrades
description: Findings from the retrieved public document.
source_sha256: 31d8b075e99562b71d10e6f34ce68de5ab8b37e51998a61bcfe34fbd142608de
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw stores runtime state in one shared SQLite database and a separate SQLite database for each agent. [Primary source](https://docs.openclaw.ai/start/why-openclaw/versioned-state-guarded-upgrades)
- OpenClaw checks the integrity and hashes of SQLite backup snapshots when it creates and publishes them. [Primary source](https://docs.openclaw.ai/start/why-openclaw/versioned-state-guarded-upgrades)
