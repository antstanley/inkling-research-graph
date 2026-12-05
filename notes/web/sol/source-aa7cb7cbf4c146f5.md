---
type: document
title: "Rate limiting - OpenClaw"
resource: https://docs.openclaw.ai/gateway/security/rate-limiting
description: Findings from the retrieved public document.
source_sha256: 84190a0c933fefc64708b300a7f6c2b0d79f2add3e0d0d703f596183331cc6d1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Gateway documentation describes a default cap of 128 concurrent unauthenticated WebSocket connections per client IP. [Primary source](https://docs.openclaw.ai/gateway/security/rate-limiting)
- The Gateway documentation states that successful webhook authentication resets the failure counter. [Primary source](https://docs.openclaw.ai/gateway/security/rate-limiting)
