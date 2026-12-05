---
type: document
title: "OpenShell - OpenClaw"
resource: https://docs.openclaw.ai/gateway/openshell
description: Findings from the retrieved public document.
source_sha256: c7dd1266b18ba75b3c5c6cf33ff850b5e5e65e62b4cd59a87176bc2126b08bce
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- OpenClaw delegates sandbox lifecycle management to the OpenShell CLI and runs sandbox commands over SSH. [Primary source](https://docs.openclaw.ai/gateway/openshell)
- In remote mode, OpenClaw copies the local workspace into the sandbox on first use and then treats the remote workspace as authoritative. [Primary source](https://docs.openclaw.ai/gateway/openshell)

## Extracted text segment 2

- In mirror mode, OpenClaw synchronizes the local workspace to the remote sandbox before executing a command and synchronizes changes back afterward. [Primary source](https://docs.openclaw.ai/gateway/openshell)
- The mirror-mode filesystem bridge anchors access to the local workspace root and revalidates resolved paths before filesystem operations. [Primary source](https://docs.openclaw.ai/gateway/openshell)
