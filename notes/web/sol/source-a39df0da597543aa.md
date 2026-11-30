---
type: document
title: "Backup - OpenClaw"
resource: https://docs.openclaw.ai/cli/backup
description: Findings from the retrieved public document.
source_sha256: 218f034f63be5a496adb9de4b9bd0d70f44b75e703a4c1134712a52475e80084
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- OpenClaw captures PostgreSQL stores sequentially, giving each store its own consistent snapshot. [Primary source](https://docs.openclaw.ai/cli/backup)
- OpenClaw validates the captured SQLite inventory during standalone archive verification. [Primary source](https://docs.openclaw.ai/cli/backup)

## Extracted text segment 2

- OpenClaw always verifies the archive manifest and payload before uploading an offsite backup, then confirms the stored size. [Primary source](https://docs.openclaw.ai/cli/backup)
- OpenClaw applies retention after a successful upload and limits pruning to matching backup keys in the selected namespace. [Primary source](https://docs.openclaw.ai/cli/backup)

## Extracted text segment 3

- OpenClaw’s SQLite backup command creates a portable snapshot of a single OpenClaw-owned database. [Primary source](https://docs.openclaw.ai/cli/backup)
- OpenClaw uses SQLite’s online backup API to capture committed WAL state without holding a long read transaction. [Primary source](https://docs.openclaw.ai/cli/backup)

## Extracted text segment 4

- OpenClaw applies the same credential redaction policy to SQLite and PostgreSQL Git exports when secret exclusion is enabled. [Primary source](https://docs.openclaw.ai/cli/backup)
- OpenClaw retains the 200 most recent backup attempts and separately preserves the latest attempt and latest success for each backup kind and target. [Primary source](https://docs.openclaw.ai/cli/backup)

## Extracted text segment 5

- OpenClaw backs up configured agent directories even when their custom roots sit outside the state directory. [Primary source](https://docs.openclaw.ai/cli/backup)
- OpenClaw uses SQLite’s online backup API to snapshot managed databases, then compacts the snapshots offline. [Primary source](https://docs.openclaw.ai/cli/backup)

## Extracted text segment 6

- OpenClaw uses an online SQLite snapshot for backup discovery so concurrent writes do not cause a valid configuration to be treated as invalid. [Primary source](https://docs.openclaw.ai/cli/backup)
- OpenClaw removes its temporary database spool when archive verification finishes and reports failure if cleanup cannot complete. [Primary source](https://docs.openclaw.ai/cli/backup)
