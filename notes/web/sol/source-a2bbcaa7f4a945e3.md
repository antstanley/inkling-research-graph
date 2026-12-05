---
type: document
title: "Rollback and recovery - OpenClaw"
resource: https://docs.openclaw.ai/install/updating/rollback-and-recovery
description: Findings from the retrieved public document.
source_sha256: a5e10ad7d2057cc29d40e016d8b46404b0135188b90a437560478dd124f3d985
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- OpenClaw uses a private server-side copy for PostgreSQL stores selected for update protection, preserving the original application schema and rows. [Primary source](https://docs.openclaw.ai/install/updating/rollback-and-recovery)
- When migrated state exceeds an older OpenClaw release’s supported format, recovery requires restoring a verified pre-update backup with its matching release. [Primary source](https://docs.openclaw.ai/install/updating/rollback-and-recovery)

## Extracted text segment 2

- Legacy in-place updates retain SQLite snapshots for manual recovery after successful activation when the source write generations could not be sealed. [Primary source](https://docs.openclaw.ai/install/updating/rollback-and-recovery)
- The updater verifies the restored Gateway before marking the update as rolled back. [Primary source](https://docs.openclaw.ai/install/updating/rollback-and-recovery)

## Extracted text segment 3

- The updater discards a staged candidate when validation fails, and the existing Gateway continues serving. [Primary source](https://docs.openclaw.ai/install/updating/rollback-and-recovery)
- OpenClaw records the installed version and the included source paths in the backup manifest. [Primary source](https://docs.openclaw.ai/install/updating/rollback-and-recovery)
