---
type: document
title: "docs.openclaw.ai"
resource: https://docs.openclaw.ai/install/updating.md
description: Findings from the retrieved public document.
source_sha256: 910489ffc0438dd4a0b216377c8ef27a4933fc73579edc219f92945b1d55d509
reading_scope: Full extracted publisher body
reviewed_chunks: 18
---

## Extracted text segment 1

- OpenClaw prepares the candidate release alongside the running installation, and the resident launcher selects it at the next Gateway startup. [Primary source](https://docs.openclaw.ai/install/updating.md)
- If an update trial fails, OpenClaw restores the previous release and restores backups only for databases whose minimum reader version was raised. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 2

- The updater prepares the target release in a separate directory while the current Gateway continues serving. [Primary source](https://docs.openclaw.ai/install/updating.md)
- The resident launcher commits the trial when the Gateway reports that it is ready. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 3

- The release rules require recorded real update runs for changes to designated update components. A missing run blocks a stable release. [Primary source](https://docs.openclaw.ai/install/updating.md)
- The Linux npm and container CI lane checks the serving version, trial outcome, database schema, and seeded data in both healthy updates and updates that crash after migration. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 4

- The source reports that a healthy host reached post-ready maintenance in about 496 seconds, leaving about 104 seconds in the 600-second startup window. [Primary source](https://docs.openclaw.ai/install/updating.md)
- Candidate Doctor removes empty snapshot directories left by cancellation after its inspection workers have finished. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 5

- Engine identification reads the committed SQLite engine anchor in a read-only transaction and avoids copying a healthy live database. [Primary source](https://docs.openclaw.ai/install/updating.md)
- The source reports that SQLite header-probe batches split and retry after a 10-second timeout. A path that still fails when probed alone causes backup refusal. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 6

- When SQLite inspection exhausts its stabilization attempts, the update status and prepared failure report record the final consistency reason code and attempt count. [Primary source](https://docs.openclaw.ai/install/updating.md)
- Update inspection and snapshot workers discover plugin metadata in the selected installation's state directory, including when older updaters request inspection. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 7

- If a database changes after the updater captures it, Candidate Doctor warns and continues from the current state while disabling automatic database restoration for that update. [Primary source](https://docs.openclaw.ai/install/updating.md)
- On macOS, reinstall and uninstall reconcile the launchd registration by service label even when the service's plist has been deleted. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 8

- Candidate pnpm installs build a project-local dependency graph and reuse the configured package store. [Primary source](https://docs.openclaw.ai/install/updating.md)
- The source says the updater waits up to 30 seconds for foreign SQLite maintenance before stopping a managed Gateway. If maintenance continues, the updater defers activation and leaves the Gateway running. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 9

- Update cleanup retires an earlier update's pre-migration database snapshot after a later update is verified as successful. [Primary source](https://docs.openclaw.ai/install/updating.md)
- Cold update-history bookkeeping checks shared-state integrity before acquiring the SQLite writer, allowing the Gateway to keep writing during the scan. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 10

- Once the installed updater supports candidate-owned admission, it can stage a target package privately so the target's own code can assess configuration, database schema, Node requirements, and plugin availability before activation. [Primary source](https://docs.openclaw.ai/install/updating.md)
- Each update attempt produces one run record with a cause drawn from a fixed set that remains visible after redaction. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 11

- On Linux, regenerating a managed Node Gateway service definition preserves the order of retained PATH entries and puts newly added managed entries first. [Primary source](https://docs.openclaw.ai/install/updating.md)
- Registry package updates check the target release's Node requirement before staging or running package lifecycle scripts. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 12

- The updater reuses unavailable package-manager backend results across phases of the same update run for a given command search path, then probes again on the next run. [Primary source](https://docs.openclaw.ai/install/updating.md)
- OpenClaw continues updating the remaining plugins after an individual plugin update fails and preserves the previous installation when possible. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 13

- Candidate validation gives snapshots and each runtime check separate time allowances that account for size. [Primary source](https://docs.openclaw.ai/install/updating.md)
- The updater releases its shared-state readers before restarting the Gateway so the new process can migrate the SQLite database in place with exclusive access. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 14

- A shell completion-cache refresh timeout allows the update to finish once the updater verifies process cleanup. Finalization records the cache phase failure and a deadline warning. [Primary source](https://docs.openclaw.ai/install/updating.md)
- If candidate activation fails, plugin rollback restores the previous npm plugin artifacts, installation records, and matching settings before restarting the previous Gateway. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 15

- OpenClaw’s standalone recovery helper can archive a completed update receipt while the original installation’s Gateway continues running. [Primary source](https://docs.openclaw.ai/install/updating.md)
- OpenClaw’s SQLite recovery accepts timestamp-only changes after confirming that the file contents are identical. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 16

- OpenClaw verifies the exact package version selected by the extended-stable npm channel before installing it. [Primary source](https://docs.openclaw.ai/install/updating.md)
- The documentation says OpenClaw publishes the new shared-state schema version only after every affected update run has been terminal for at least five minutes. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 17

- OpenClaw's update report records the outcome, phase durations, failed steps, and verification results. [Primary source](https://docs.openclaw.ai/install/updating.md)
- The FreeBSD service diagnostic identifies which OpenClaw rc.d definitions the native configuration selects. [Primary source](https://docs.openclaw.ai/install/updating.md)

## Extracted text segment 18

- On Windows, OpenClaw checks native process command lines and working directories when deciding whether to reclaim updater runtimes. [Primary source](https://docs.openclaw.ai/install/updating.md)
- Background command completion can trigger a follow-up turn in the originating session even when recurring automations are disabled. [Primary source](https://docs.openclaw.ai/install/updating.md)
