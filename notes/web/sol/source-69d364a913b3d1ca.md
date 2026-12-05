---
type: document
title: "Manage the Gateway service - OpenClaw"
resource: https://docs.openclaw.ai/cli/gateway/service
description: Findings from the retrieved public document.
source_sha256: 6640a230d8ed27a9d2b629f7fd88769d3b85d750c17ac67cc6f4e8ad432c3a5a
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- When Gateway installation runs from a temporary copy, the service uses the same OpenClaw version from the state directory’s npm folder. [Primary source](https://docs.openclaw.ai/cli/gateway/service)
- The Gateway status command reports whether the service process is running separately from whether the Gateway is ready. [Primary source](https://docs.openclaw.ai/cli/gateway/service)

## Extracted text segment 2

- A forced reinstall with no runtime option retains a supported Node or Bun executable recorded for an unpinned service that has no wrapper. [Primary source](https://docs.openclaw.ai/cli/gateway/service)
- The installer caps the automatic Node old-space budget at 75% of usable memory capacity to leave room for native memory. [Primary source](https://docs.openclaw.ai/cli/gateway/service)

## Extracted text segment 3

- The OpenClaw installer sets the managed Gateway’s heap budget, which takes effect at service startup and stays fixed while the Gateway runs. [Primary source](https://docs.openclaw.ai/cli/gateway/service)
- When token authentication requires a SecretRef-managed token, the Gateway installer checks that the reference resolves and keeps the resolved token out of service environment metadata. [Primary source](https://docs.openclaw.ai/cli/gateway/service)
