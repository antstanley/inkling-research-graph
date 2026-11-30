---
type: document
title: "Workspace access - OpenClaw"
resource: https://docs.openclaw.ai/gateway/sandboxing/workspace-access
description: Findings from the retrieved public document.
source_sha256: a5eed6c4ef3e686a2ad99f1b7d25dde7a0d401051e221e97f27e88f04060f5da
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- OpenClaw limits agent workspace access to read-only when a role requires sandboxing and the configuration grants read/write access. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/workspace-access)
- OpenClaw serializes file-tool operations that target the same physical file. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/workspace-access)

## Extracted text segment 2

- The base refresh preserves saved guest files, ignored guest data, and empty directories. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/workspace-access)
- OpenClaw stores pending results and rollback journals in SQLite. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/workspace-access)

## Extracted text segment 3

- OpenClaw preserves concurrent guest writes as conflicts when it rechecks the target before applying a base refresh. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/workspace-access)
- OpenClaw reports cumulative timings for pause phases that last at least one second. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/workspace-access)
