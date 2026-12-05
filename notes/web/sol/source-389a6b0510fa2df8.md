---
type: document
title: "Config hot reload - OpenClaw"
resource: https://docs.openclaw.ai/gateway/configuration/hot-reload
description: Findings from the retrieved public document.
source_sha256: bb233164b09fa7da22e320b7a9a17389afb31e81a71d99a306273e780c4a18bc
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Gateway automatically applies revisioned configuration snapshots. Runtime consumers keep using the last successfully applied snapshot until the replacement commits. [Primary source](https://docs.openclaw.ai/gateway/configuration/hot-reload)
- The Gateway classifies changes by the longest matching configuration prefix, which determines whether to restart, hot reload, or update the snapshot without a reload action. [Primary source](https://docs.openclaw.ai/gateway/configuration/hot-reload)

## Extracted text segment 2

- When a policy change requires a session event to be admitted again, its owner retries the same occurrence under the current policy up to twice. [Primary source](https://docs.openclaw.ai/gateway/configuration/hot-reload)
- A Gateway replacement or in-process restart preserves queued notification handoff when it keeps the same session store. [Primary source](https://docs.openclaw.ai/gateway/configuration/hot-reload)

## Extracted text segment 3

- OpenClaw applies valid TLS certificate replacements to existing and future HTTPS listeners without interrupting connections. [Primary source](https://docs.openclaw.ai/gateway/configuration/hot-reload)
- During plugin hot reload, queued agent requests wait for the replacement runtime or resume on the previous runtime after a successful rollback. [Primary source](https://docs.openclaw.ai/gateway/configuration/hot-reload)
