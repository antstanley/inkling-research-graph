---
type: document
title: "Models CLI - OpenClaw"
resource: https://docs.openclaw.ai/concepts/models
description: Findings from the retrieved public document.
source_sha256: 42fe340e777f605261158a1359a1dd2181d6ffe1010f967d34d48eb6a64aa4fc
reading_scope: Selected publisher passages
---

- OpenClaw model references identify the provider and model to use. Runtime selection follows a separate policy. [Primary source](https://docs.openclaw.ai/concepts/models)
- OpenClaw rotates authentication profiles within the current provider before advancing to the next fallback model. [Primary source](https://docs.openclaw.ai/concepts/models)
- The Gateway shares one model catalog across the CLI, Control UI, and native apps. Ordinary listing requests return published results immediately and refresh a provider in the background when its list is over 15 minutes old and its response cache has expired. [Primary source](https://docs.openclaw.ai/concepts/models)
