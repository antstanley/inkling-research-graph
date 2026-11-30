---
type: document
title: "Offline and reconnect - OpenClaw"
resource: https://docs.openclaw.ai/web/control-ui/offline-and-reconnect
description: Findings from the retrieved public document.
source_sha256: 2818b1e3ac36383cf8a5f1b9f4b4b2b41b55e48ab50b1e1a30b6fc18e2686865
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- After a successful sign-in, the Control UI can reopen its cached interface, sidebar, conversation, and drafts while the Gateway is unreachable. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)
- The Control UI keeps queued session edits in memory, so closing or reloading the tab clears unsent changes. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)

## Extracted text segment 2

- The source reports that the warm-reload transcript cache keeps up to 80 recent rows, plus rows from the same history entry. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)
- The service worker retains the current and previous complete builds so older open documents can still load their cached files. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)

## Extracted text segment 3

- Unsaved file edits block automatic and in-app reloads even after their previews close. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)
- Inline visualizations retain their iframe and local interaction state during a temporary disconnect from the same Gateway and account. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)

## Extracted text segment 4

- When reconnecting to the same Gateway and account, the browser requests conversation history changes since its last cursor while refreshing the sidebar in parallel. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)
- The browser stores queued attachments as binary blobs in IndexedDB and keeps delivery metadata and payload references in session storage. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)

## Extracted text segment 5

- The Control UI verifies the migrated metadata before deleting the older source record. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)
- Authenticated app documents include configuration that lets the first render display the configured assistant identity before the WebSocket connects. [Primary source](https://docs.openclaw.ai/web/control-ui/offline-and-reconnect)
