---
type: document
title: "Updating - OpenClaw"
resource: https://docs.openclaw.ai/install/updating
description: Findings from the retrieved public document.
source_sha256: 4905bcfb621badd1603c5a1df3b3c52f7e9fcfb81b5c633f96a43b1a6e7ae284
reading_scope: Full extracted publisher body
reviewed_chunks: 18
---

## Extracted text segment 1

- OpenClaw prepares updates for Git checkouts and global npm, pnpm, and Bun installs in a separate release directory while the current Gateway continues serving. [Primary source](https://docs.openclaw.ai/install/updating)
- The resident launcher starts the candidate release as a trial and commits it when the Gateway reports readiness. [Primary source](https://docs.openclaw.ai/install/updating)
- If the trial fails, the launcher restores the previous release and restores database snapshots only for databases whose minimum reader version increased. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 2

- Boot uses discoverDatabases to inventory state stores and plan schema changes before modifying live databases. It creates recovery images only for databases whose minimum reader version rises. [Primary source](https://docs.openclaw.ai/install/updating)
- Launcher format 4 uses the target release’s restore manifest to remove files recorded as having no preimage, restore recorded images, and switch back to the previous release. [Primary source](https://docs.openclaw.ai/install/updating)
- A release switch requires exclusive access to state stores. The outgoing Gateway closes its state consumers and identity descriptors before releasing its ownership lock. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 3

- OpenClaw requires recorded runs for changes to designated update components. A missing run blocks stable release. [Primary source](https://docs.openclaw.ai/install/updating)
- The Linux npm and container CI lane checks healthy updates and post-migration crashes by verifying the serving version, trial result, schema, and seeded data. [Primary source](https://docs.openclaw.ai/install/updating)
- The source reports that one healthy host took about 496 seconds to reach post-ready maintenance, leaving about 104 seconds in the 600-second startup window. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 4

- The serving Gateway records the update failure reason and its running version after rollback. [Primary source](https://docs.openclaw.ai/install/updating)
- When a package rescan finds changes limited to change time or link count, it rechecks the affected entries and proceeds with a warning if their contents match. [Primary source](https://docs.openclaw.ai/install/updating)
- SQLite migrations that raise the minimum supported schema retain recovery images by target build generation, allowing separate images for two builds of the same version. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 5

- Candidate Doctor repairs retained ISO-8601 session end timestamps before session admission and updates indexed timing while preserving the original backup. [Primary source](https://docs.openclaw.ai/install/updating)
- Engine identification uses an isolated read-only transaction on healthy live SQLite databases and retains private recovery for hot rollback journals and incomplete WAL families. [Primary source](https://docs.openclaw.ai/install/updating)
- On Linux, managed updates use a separate user service and slice to keep the update handoff independent of Gateway restarts and the Gateway unit’s memory limit. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 6

- On Linux, update workers use kernel procfs process identities to verify driver ancestry when the native process helper fails to load. [Primary source](https://docs.openclaw.ai/install/updating)
- SQLite update backup admission reserves space for retained backups and writable rollback images, then checks rollback space again before moving the current databases. [Primary source](https://docs.openclaw.ai/install/updating)
- The source reports that cold transcript navigation backfill uses about ten minutes of archive work per Doctor invocation and finishes the current archive transaction before stopping. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 7

- OpenClaw Doctor can continue an otherwise valid migration from the current database state when data changed after the updater captured its backup. The receipt disables automatic database restoration for that update to protect newer data. [Primary source](https://docs.openclaw.ai/install/updating)
- After plugins converge, Doctor can use a narrower pass when only model retirement remains and configuration inputs and validated settings are unchanged. [Primary source](https://docs.openclaw.ai/install/updating)
- When stopping a macOS LaunchAgent, the updater waits for both the launchd process and the verified serving Gateway child to exit before proceeding, giving the child time to release its database connections. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 8

- The updater verifies package integrity by checking file hashes, sizes, and required executable permissions. [Primary source](https://docs.openclaw.ai/install/updating)
- The source reports that the updater waits up to 30 seconds for foreign SQLite maintenance before stopping a managed Gateway. If maintenance remains busy, the Gateway stays running and activation is deferred. [Primary source](https://docs.openclaw.ai/install/updating)
- The updater treats channel outages as warnings after it verifies core readiness on the expected Gateway build. Detailed readiness responses still report HTTP 503 and list the failing channels. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 9

- After a Doctor child exits, even unsuccessfully, the updater drains retained handles for the affected shared-state database. The next access rechecks the schema and rejects versions newer than the updater supports. [Primary source](https://docs.openclaw.ai/install/updating)
- SQLite upgrades default to a database-wide quick check, full integrity checks on tables the migration rewrites or reindexes, and foreign-key checks. [Primary source](https://docs.openclaw.ai/install/updating)
- After a namespace-less Linux Gateway crash, ownership verification requires explicit recovery because an expired lease and host-local PID observations cannot establish that a process in another PID namespace has stopped. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 10

- The OpenClaw updater prepares a separate release while the existing Gateway continues serving. [Primary source](https://docs.openclaw.ai/install/updating)
- The documentation says update preparation requires at least 1.4 GB of free space on the installation filesystem. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 11

- Shared Gateway update failure reports retain specific refusal codes and recovery guidance while removing private paths and process IDs. [Primary source](https://docs.openclaw.ai/install/updating)
- After package replacement, the updater runs compatibility config reads in a fresh process using the updated package and its dependencies. This also applies to updates driven by version 2026.9.4. [Primary source](https://docs.openclaw.ai/install/updating)
- Native pnpm updates relocate launcher paths before publication. If a published launcher points to a missing target, the update fails and restores the previous launchers. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 12

- OpenClaw registry updates check the target release’s Node.js requirement before staging or running package lifecycle scripts. [Primary source](https://docs.openclaw.ai/install/updating)
- After an external reinstall changes the installation root, Gateway startup rebinds stale or dangling managed plugin host links to the current installation. [Primary source](https://docs.openclaw.ai/install/updating)
- On versions that support preinstallation checks, OpenClaw test-boots the Gateway on copied state before stopping the running service. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 13

- Current OpenClaw updaters verify Doctor and Gateway startup after activation and support rollback. [Primary source](https://docs.openclaw.ai/install/updating)
- Older OpenClaw updaters can rehearse candidate startup on a temporary loopback port while the serving Gateway keeps its configured ports. [Primary source](https://docs.openclaw.ai/install/updating)
- Release-managed Gateway startup applies supported SQLite and PostgreSQL migrations in place for shared state and agent stores. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 14

- OpenClaw recovery restores the previous Gateway build if the new release fails to start before migrating state. [Primary source](https://docs.openclaw.ai/install/updating)
- Update schema inspection and rehearsal use SQLite online backup with a pinned read transaction to include committed WAL data while the Gateway continues writing. [Primary source](https://docs.openclaw.ai/install/updating)
- On supported POSIX npm updates, the recovery helper’s repair action resumes the recorded package publication. Plugin, migration, and service recovery remain separate. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 15

- OpenClaw’s read-only recovery status can report unfinished updates even if the lease database is missing or replaced. [Primary source](https://docs.openclaw.ai/install/updating)
- OpenClaw archives the completed receipt before preparing a new update. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 16

- OpenClaw’s update and repair commands can settle interrupted package publications. Resuming a publication requires the recorded updater and helper processes to have exited. [Primary source](https://docs.openclaw.ai/install/updating)
- Automatic rollback preserves newer writes in compatible databases. If the previous runtime cannot read those databases, OpenClaw retains the candidate and recovery artifacts. [Primary source](https://docs.openclaw.ai/install/updating)
- For package installations, the extended-stable channel verifies and installs the exact version selected by the public npm selector. Missing or inconsistent registry data halts the update. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 17

- OpenClaw 2026.9.2 applies the schema migration before publishing the new schema version. [Primary source](https://docs.openclaw.ai/install/updating)
- OpenClaw uses one persistent run identifier across chat, CLI, Control UI, and automatic updates. [Primary source](https://docs.openclaw.ai/install/updating)

## Extracted text segment 18

- The FreeBSD diagnostic identifies which OpenClaw rc.d definitions the native configuration selects. [Primary source](https://docs.openclaw.ai/install/updating)
- Operators can preview migration cleanup metadata while the Gateway is running. [Primary source](https://docs.openclaw.ai/install/updating)
