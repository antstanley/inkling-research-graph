---
type: document
title: "Update repair and recovery - OpenClaw"
resource: https://docs.openclaw.ai/cli/update/repair-and-recovery
description: Findings from the retrieved public document.
source_sha256: af1e576eea6d3978931687fb3683602008350db9fb828f2615e241701dc0f306
reading_scope: Full extracted publisher body
reviewed_chunks: 9
---

## Extracted text segment 1

- OpenClaw previews a sanitized issue report and asks for separate confirmation before submitting it. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
- OpenClaw keeps the serving Gateway running when an update candidate fails validation. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)

## Extracted text segment 2

- Doctor verifies a SQLite snapshot by comparing the digest of the entire image, including its normalized WAL-mode header. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
- OpenClaw blocks migration when an agent database's SQLite schema version differs from the version in its ownership metadata. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)

## Extracted text segment 3

- Doctor preserves retained updater directories when it cannot verify ownership or determine whether a process is still active. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
- For Docker image-layer package updates, the updater keeps a verified package copy available for rollback until activation is confirmed. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)

## Extracted text segment 4

- OpenClaw update repair archives completed control journals in the recovery evidence directory. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
- OpenClaw update repair treats extra files under dist as warnings, except that extra package.json files block settlement. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)

## Extracted text segment 5

- OpenClaw repair replaces cancelled update custody with its own claim in a single transaction and releases the claim after finalization. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
- OpenClaw repair checks each run independently when reconciling a SQLite update ledger and preserves its failure history. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)

## Extracted text segment 6

- Acknowledging historical update failures clears their Doctor repair prompts while preserving their failed status and details. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
- In JSON mode, update repair writes a single JSON document to stdout and sends Doctor panels and other diagnostics to stderr. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)

## Extracted text segment 7

- Stall diagnostics list up to eight descendant processes, with a process ID, parent process ID, and executable name when available. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
- On Linux, when a filesystem rejects a rename that would prevent overwriting the destination, native auto mode moves a legacy audit file by creating an exclusive hard link and then removing the original name. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)

## Extracted text segment 8

- OpenClaw status estimates recovery copy sizes using a bounded scan of metadata and file sizes. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
- After a cleanup deletion fails, the update reports a warning and the next update retries the deletion. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)

## Extracted text segment 9

- Cleanup protects every capture when update history is unreadable. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
- Cleanup records its intent durably before removing recovery artifacts. [Primary source](https://docs.openclaw.ai/cli/update/repair-and-recovery)
