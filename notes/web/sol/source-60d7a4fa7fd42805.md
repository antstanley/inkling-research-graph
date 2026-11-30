---
type: document
title: "Node.js - OpenClaw"
resource: https://docs.openclaw.ai/install/node
description: Findings from the retrieved public document.
source_sha256: ba1abfc7733e9a47a1b2595216198ab5f5945a1761d27e8dae032410b41807a5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw supports Node 24.16.0 or later on the 24.x line and Node 26.1.0 or later on the 26.x line when its linked SQLite library is safe from the WAL-reset issue. [Primary source](https://docs.openclaw.ai/install/node)
- When OpenClaw starts under an incompatible Node.js runtime, it checks available runtimes for SQLite compatibility and retries the original command with the first one that passes. [Primary source](https://docs.openclaw.ai/install/node)
