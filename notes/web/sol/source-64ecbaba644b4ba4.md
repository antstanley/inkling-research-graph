---
type: document
title: "Integrity, troubleshooting, and recovery - OpenClaw"
resource: https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery
description: Findings from the retrieved public document.
source_sha256: 5dc3cd9d72a5e941f4b2b5af54ea1181b0dbc78ae04328a61b639d1119e65a5e
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- The OpenClaw Gateway process owns every OpenClaw database and its state. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- OpenClaw records schema and integrity validation results in a clean-close seal that a later process can reuse if it matches the database. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)

## Extracted text segment 2

- A matching database seal lets startup reuse previously validated facts without inspecting the database again. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- The source specifies that Gateway runs full integrity and foreign-key checks in a low-priority read-only child process, with at most two scans running concurrently. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)

## Extracted text segment 3

- The source reports that Gateway waits up to five seconds for agent database inspections during startup. Unfinished stores remain pending while inspection continues after the listener is ready. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- The SQLite worker repairs missing or changed required indexes atomically after Gateway sidecars are ready and before admitting the agent. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)

## Extracted text segment 4

- Each database path can publish its clean-close seal once its own resources settle, even while another path still has pending work. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- A read-only child process checks the agent database schema version and optional writer build in one SQLite transaction that includes committed WAL changes. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)

## Extracted text segment 5

- Live SQLite snapshots use the online backup API and pin committed pages only while acquiring the snapshot, allowing writers to continue. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- Full memory rebuilds prepare derived tables in temporary shadow databases and publish those tables in a single worker transaction. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)

## Extracted text segment 6

- Doctor verifies full SQLite backups of shared state and selected agent databases, including their WAL contents, before restoring the selected stores. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- The source reports that foreground startup database checks and session maintenance handle up to two databases at a time. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)

## Extracted text segment 7

- The reference Gateway client retries startup refusals with the original request ID and input until the request deadline or cancellation. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- Eligible SQLite stores can serve reads from committed snapshots while integrity inspection continues to block writes. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)

## Extracted text segment 8

- Shared-state and agent writers refresh SQLite query planner statistics during each 30-minute WAL maintenance pass after a successful checkpoint. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- OpenClaw's deep status and Doctor warn after two consecutive blocked WAL checkpoints. A single blocked checkpoint triggers a warning when the WAL exceeds both twice the database size and 64 MiB. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)

## Extracted text segment 9

- The source describes a blocked SQLite checkpoint as one that checkpoints fewer frames than the total, even if PASSIVE mode reports busy=0. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- OpenClaw Doctor saves a WAL-aware database copy and a lossless export before removing orphan task delivery rows. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)

## Extracted text segment 10

- A complete recovery point includes the matching package, configuration, shared state, and every agent database. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
- Schema 21 derives meeting-transcript selectors and bounded delivery-retention columns from canonical JSON. [Primary source](https://docs.openclaw.ai/reference/database-schemas/integrity-and-recovery)
