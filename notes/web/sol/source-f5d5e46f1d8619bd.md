---
type: document
title: "Node file transfers - OpenClaw"
resource: https://docs.openclaw.ai/nodes/file-transfers
description: Findings from the retrieved public document.
source_sha256: c12c5f608246fe65622e22e8cd09bdb8b92a79a22c35595c2c02e4931d9ae410
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Control UI stages terminal uploads on the paired node and inserts a shell-quoted path without executing the uploaded file. [Primary source](https://docs.openclaw.ai/nodes/file-transfers)
- Gateway workspace document reads and writes reject symbolic links when files are mapped to a paired node. [Primary source](https://docs.openclaw.ai/nodes/file-transfers)

## Extracted text segment 2

- The OpenClaw documentation states that bounded replies cap single-reply file reads at 2 MiB on the selected node. [Primary source](https://docs.openclaw.ai/nodes/file-transfers)
- OpenClaw verifies the admitted size and SHA-256 digest before publishing a file received through the node channel. [Primary source](https://docs.openclaw.ai/nodes/file-transfers)
