---
type: document
title: "Updating - OpenClaw"
resource: https://docs.openclaw.ai/install/updating
description: Findings from the retrieved public document.
source_sha256: 4905bcfb621badd1603c5a1df3b3c52f7e9fcfb81b5c633f96a43b1a6e7ae284
reading_scope: Selected publisher passages
---

- OpenClaw stages the target release in a separate directory so the current Gateway can keep serving during preparation. [Primary source](https://docs.openclaw.ai/install/updating)
- The resident launcher starts the candidate as a trial and commits it when the Gateway reports readiness. If the trial fails, the launcher restores the previous release and the recorded database preimages. [Primary source](https://docs.openclaw.ai/install/updating)
- The release updater covers Git checkouts and global installations made with npm, pnpm, or Bun. [Primary source](https://docs.openclaw.ai/install/updating)
