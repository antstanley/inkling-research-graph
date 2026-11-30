---
type: document
title: "Configuration — audit, logging, diagnostics, and telemetry - OpenClaw"
resource: https://docs.openclaw.ai/gateway/config-observability
description: Findings from the retrieved public document.
source_sha256: 80ffa042e1b2c4c3a6c7d8bd57058d5c0b98a7d312b3f6d3f1cd7fd2f42a2903
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Gateway stores metadata-only audit events for agent runs and tool actions in a shared state database. The documentation specifies a 30-day retention period and a cap of 100,000 rows. [Primary source](https://docs.openclaw.ai/gateway/config-observability)
- OpenClaw supports separate OpenTelemetry endpoints for traces, metrics, and logs. Each configured endpoint overrides the shared endpoint for its own signal. [Primary source](https://docs.openclaw.ai/gateway/config-observability)
