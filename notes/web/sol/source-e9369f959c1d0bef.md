---
type: document
title: "Environment variables - OpenClaw"
resource: https://docs.openclaw.ai/gateway/configuration/environment-variables
description: Findings from the retrieved public document.
source_sha256: 2fa5f74b75b6100408029702e6ba05182428d9aeb77b813a6b0850b1dcd37248
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw reads environment variables from its parent process and uses two .env files as fallback sources for unset variables. [Primary source](https://docs.openclaw.ai/gateway/configuration/environment-variables)
- When substituting environment variables in configuration strings, OpenClaw emits a warning and leaves missing or empty variables visibly unresolved. [Primary source](https://docs.openclaw.ai/gateway/configuration/environment-variables)
