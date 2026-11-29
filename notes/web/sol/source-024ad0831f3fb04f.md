---
type: document
title: "Configuration — agents - OpenClaw"
resource: https://docs.openclaw.ai/gateway/config-agents
description: Findings from the retrieved public document.
source_sha256: d17b30aa336542624b7a16f08dc48172a324f5e054d6b2c88cf6ffefd48d81ba
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw marks multi-agent fleets with explicit ownership at creation. These fleets use bindings or surface-specific agent IDs to route channels and ambient services. [Primary source](https://docs.openclaw.ai/gateway/config-agents)
- A sole named agent uses the same default workspace and shared authentication store as the agent named main. [Primary source](https://docs.openclaw.ai/gateway/config-agents)
- Onboarding migrates legacy agent:main:* session history to the sole named agent before it finishes. [Primary source](https://docs.openclaw.ai/gateway/config-agents)
