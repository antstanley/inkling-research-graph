---
type: document
title: "Versioning contract - OpenClaw"
resource: https://docs.openclaw.ai/reference/database-schemas/versioning
description: Findings from the retrieved public document.
source_sha256: 067d3f462764f9dab9e0f93ad26482a418eec319832cbcb4d0566a016ff40c67
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- A build admits a database when its supported schema version meets or exceeds the database’s reader floor. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)
- OpenClaw checks registered stores during Gateway startup before serving requests. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)

## Extracted text segment 2

- Agent schema 31 moves memory index revision updates from six row triggers into the batch writer’s transaction. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)
- OpenClaw validates database structure as well as schema version because tables, columns, indexes, and triggers can change at the same version. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)

## Extracted text segment 3

- Meeting caption retry lookups use a nonunique partial index that includes only rows with a non-null utterance ID. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)
- Agent schema 30 adds per-row trajectory payload codecs and nullable compressed storage while keeping existing text rows readable without rewriting the full table. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)

## Extracted text segment 4

- Agent schema 25 moves session validation into writers, which check the final serialized inputs before executing SQL. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)
- Worker preparation adds a nullable purpose column while keeping shared-state schema 17. Existing rows have a NULL purpose and are treated as reserves. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)

## Extracted text segment 5

- The source describes a database runner that applies migration content before publishing the new schema version so the OpenClaw 2026.9.2 updater can finish. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)
- The source states that removing a skill excludes it from future selections while existing sessions keep their selected revisions. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)

## Extracted text segment 6

- Scoped migration restores apply the declared tables and version metadata in a single transaction. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)
- Agent schema 40 commits the session row and its creation receipt in the same transaction. [Primary source](https://docs.openclaw.ai/reference/database-schemas/versioning)
