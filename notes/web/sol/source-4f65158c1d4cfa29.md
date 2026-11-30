---
type: document
title: "Code Mode executors - OpenClaw"
resource: https://docs.openclaw.ai/tools/code-mode/executors
description: Findings from the retrieved public document.
source_sha256: c9103d4a6da2bc4ce37447a81e88686eb36a128e7145e6881ddee662d9e081b9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw Code Mode uses Node by default when enabled, and both executors run the same plain JavaScript cells. [Primary source](https://docs.openclaw.ai/tools/code-mode/executors)
- Node keeps a live worker context while a cell is suspended, while QuickJS can save the guest state as a snapshot and release its worker. [Primary source](https://docs.openclaw.ai/tools/code-mode/executors)
