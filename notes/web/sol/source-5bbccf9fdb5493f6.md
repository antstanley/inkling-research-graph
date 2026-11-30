---
type: document
title: "Gateway lock - OpenClaw"
resource: https://docs.openclaw.ai/gateway/gateway-lock
description: Findings from the retrieved public document.
source_sha256: 866be312b3b650e0ca434973dbc24c589bd03c1fb3fa18b446e90477bcc0df58
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Gateway startup acquires ownership of the state directory before publishing compatibility metadata or opening its listener. [Primary source](https://docs.openclaw.ai/gateway/gateway-lock)
- The documentation says a starting or restarting Gateway waits up to five minutes for another OpenClaw process to release state ownership. [Primary source](https://docs.openclaw.ai/gateway/gateway-lock)

## Extracted text segment 2

- OpenClaw's diagnostic recovery command clears a matching SQLite Gateway lease only while it holds exclusive control of the state. [Primary source](https://docs.openclaw.ai/gateway/gateway-lock)
- The source reports that on Ubuntu 24.04 with systemd 255, enabling RestrictSUIDSGID caused the seccomp filter to return ENOSYS for openat2. [Primary source](https://docs.openclaw.ai/gateway/gateway-lock)
