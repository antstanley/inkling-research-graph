---
type: document
title: "Automations (cron) - OpenClaw"
resource: https://docs.openclaw.ai/cli/cron
description: Findings from the retrieved public document.
source_sha256: cad0d3b93cd7c072f839a5e59099bf4c7a92d6060e35aeaf601653bfe5ef91bf
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The OpenClaw automation CLI manages jobs for the Gateway scheduler. [Primary source](https://docs.openclaw.ai/cli/cron)
- An isolated session gives each automation run a fresh transcript and session ID. [Primary source](https://docs.openclaw.ai/cli/cron)

## Extracted text segment 2

- Recurring automation jobs retry with exponential backoff after consecutive errors and resume their normal schedule after a successful run. [Primary source](https://docs.openclaw.ai/cli/cron)
- Automation job definitions, pending runtime state, and run history are stored in a shared SQLite database. [Primary source](https://docs.openclaw.ai/cli/cron)

## Extracted text segment 3

- The scheduler saves the switched provider and model for the active run and allows up to two model-switch retries after the initial attempt. [Primary source](https://docs.openclaw.ai/cli/cron)
- The Gateway applies run-history filters before dividing the results into pages. [Primary source](https://docs.openclaw.ai/cli/cron)

## Extracted text segment 4

- OpenClaw’s JSON output for automation listings and job details includes a status derived from whether the job is enabled, its running timestamp, and its last run status. [Primary source](https://docs.openclaw.ai/cli/cron)
- The OpenClaw CLI reference states that per-job scratch data is stored in the shared state database and capped at 256 KiB. [Primary source](https://docs.openclaw.ai/cli/cron)
