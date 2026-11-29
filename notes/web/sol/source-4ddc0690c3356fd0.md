---
type: document
title: "Configuration - OpenClaw"
resource: https://docs.openclaw.ai/gateway/configuration
description: Findings from the retrieved public document.
source_sha256: 5692790c60738275ad529750e669151233cd7962cf4445782a86a04b5057aedc
reading_scope: Extracted publisher prose
---

- OpenClaw uses optional JSON5 configuration to customize channels, access rules, models, and automation. If the file is absent, it uses safe defaults. [Primary source](https://docs.openclaw.ai/gateway/configuration)
- The Gateway’s JSON Schema drives validation and the Control UI. Plugin and channel schemas are merged when the manifest registry loads. [Primary source](https://docs.openclaw.ai/gateway/configuration)
- If configuration remains invalid after eligible migrations, Gateway startup fails. If a hot reload is invalid, the running Gateway keeps the last accepted configuration. [Primary source](https://docs.openclaw.ai/gateway/configuration)
