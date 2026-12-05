---
type: document
title: "Legacy state migration - OpenClaw"
resource: https://docs.openclaw.ai/cli/doctor/state-migrations
description: Findings from the retrieved public document.
source_sha256: 2b81ee6f5f0c5c1ece21e4657ee77d5fb6ff08726c2fe38e82c4a93b55e87b3b
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- OpenClaw Doctor verifies migrated SQLite rows and records a migration receipt before removing the legacy source. [Primary source](https://docs.openclaw.ai/cli/doctor/state-migrations)
- If Doctor is interrupted during a batched SQLite repair, committed batches stay in the database and a rerun repairs the remaining rows. [Primary source](https://docs.openclaw.ai/cli/doctor/state-migrations)

## Extracted text segment 2

- During preflight, Doctor imports recognized legacy workspace setup files and gives any existing SQLite setup record precedence. [Primary source](https://docs.openclaw.ai/cli/doctor/state-migrations)
- The source says Doctor reports agent database schema upgrades with the database path and the observed versions before and after the upgrade. [Primary source](https://docs.openclaw.ai/cli/doctor/state-migrations)

## Extracted text segment 3

- The media repair transaction validates every transcript and trajectory row before committing. Invalid JSON in either store rolls back the media changes. [Primary source](https://docs.openclaw.ai/cli/doctor/state-migrations)
- Doctor inspects and repairs media and historical-directive archives one JSONL record at a time, so it can process large zstd archives without loading the entire decoded archive into one JavaScript string. [Primary source](https://docs.openclaw.ai/cli/doctor/state-migrations)

## Extracted text segment 4

- During an update, Doctor verifies and reuses the installed updater's original recovery copy and keeps it unchanged. [Primary source](https://docs.openclaw.ai/cli/doctor/state-migrations)
- Standalone Doctor reuses its newest sealed copy only when the retained payloads and the complete current inventory match exactly. [Primary source](https://docs.openclaw.ai/cli/doctor/state-migrations)
