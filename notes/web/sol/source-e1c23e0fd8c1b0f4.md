---
type: document
title: "Set up OpenTelemetry export - OpenClaw"
resource: https://docs.openclaw.ai/gateway/opentelemetry/setup
description: Findings from the retrieved public document.
source_sha256: d64fa9af7418c2a308c3f6371e5ad2852d9b72504c316c59f0b5fb20b0c3dd6a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- When the OpenTelemetry plugin is loaded, changes to diagnostics.otel replace only the exporter service while Gateway connections stay active. [Primary source](https://docs.openclaw.ai/gateway/opentelemetry/setup)
- The Gateway's exporter health snapshot reports OTLP failures and recoveries after the exporter's built-in retries finish. [Primary source](https://docs.openclaw.ai/gateway/opentelemetry/setup)
