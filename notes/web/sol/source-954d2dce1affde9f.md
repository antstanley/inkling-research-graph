---
type: document
title: "Other update methods - OpenClaw"
resource: https://docs.openclaw.ai/install/updating/update-methods
description: Findings from the retrieved public document.
source_sha256: efa75e178287d0651e30dabf764d8b0118eddaab0f4b3451199a48bcc2411d6a
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The OpenClaw updater verifies that a replacement installation works before retiring the current installation. [Primary source](https://docs.openclaw.ai/install/updating/update-methods)
- The source-server update script builds the candidate release before changing the checkout that serves the running Gateway. [Primary source](https://docs.openclaw.ai/install/updating/update-methods)

## Extracted text segment 2

- The source says the source-build transaction restores the previous build output and restarts the selected Gateway through its native service manager after a settled build failure. [Primary source](https://docs.openclaw.ai/install/updating/update-methods)
- The source says the Gateway exits with status 78 when an image upgrade requires a state migration, and the generated systemd unit suppresses automatic retries for that status. [Primary source](https://docs.openclaw.ai/install/updating/update-methods)

## Extracted text segment 3

- OpenClaw stages global npm updates in a temporary prefix and verifies the packaged file inventory before replacing the installed package. [Primary source](https://docs.openclaw.ai/install/updating/update-methods)
- Gateways with installation-replacement detection stop accepting new work when the installed build changes and give active work a bounded shutdown window. [Primary source](https://docs.openclaw.ai/install/updating/update-methods)

## Extracted text segment 4

- The updater checks known database sizes before staging and reevaluates the full inventory before migration. [Primary source](https://docs.openclaw.ai/install/updating/update-methods)
- For direct CLI updates, operator-set temporary directory variables override managed-service defaults. [Primary source](https://docs.openclaw.ai/install/updating/update-methods)
