---
type: document
title: "Session management - OpenClaw"
resource: https://docs.openclaw.ai/concepts/session
description: Findings from the retrieved public document.
source_sha256: 4543441d98756560216fd0d9d6adcc854b004d27f22555200280a4a91f8d334b
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- OpenClaw routes inbound messages to sessions according to their origin, such as direct messages, group chats, or scheduled jobs. [Primary source](https://docs.openclaw.ai/concepts/session)
- The OpenClaw documentation says an incognito thread expires 24 hours after creation or when the Gateway restarts, whichever happens first. [Primary source](https://docs.openclaw.ai/concepts/session)

## Extracted text segment 2

- First turns can start concurrently across independent sessions, while requests within a single session stay ordered. [Primary source](https://docs.openclaw.ai/concepts/session)
- A graceful Gateway shutdown records a recovery marker for each running root session. [Primary source](https://docs.openclaw.ai/concepts/session)

## Extracted text segment 3

- The source states that entry writes trigger background disk-budget checks at most once every 30 minutes. [Primary source](https://docs.openclaw.ai/concepts/session)
- Cleanup defers further deletion when a SQLite write-ahead log checkpoint is incomplete, preserving archives and session history. [Primary source](https://docs.openclaw.ai/concepts/session)
