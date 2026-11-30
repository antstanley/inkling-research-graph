---
type: document
title: "Env vars and .env loading - OpenClaw"
resource: https://docs.openclaw.ai/help/faq/env-vars
description: Findings from the retrieved public document.
source_sha256: afb493a9c2ac0f7c2b824ab2193b06fef292944bcddc9d0b45913b9be2fe7a1a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw reads environment variables from its parent process, and existing values normally take precedence over values in either .env file. [Primary source](https://docs.openclaw.ai/help/faq/env-vars)
- When shell import is enabled, OpenClaw runs the login shell and imports only expected variables that are missing. [Primary source](https://docs.openclaw.ai/help/faq/env-vars)
