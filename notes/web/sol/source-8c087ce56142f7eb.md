---
type: document
title: "Health checks - OpenClaw"
resource: https://docs.openclaw.ai/gateway/health
description: Findings from the retrieved public document.
source_sha256: 73ae7bf9537543da6b7246194d62a4bec9a889dad8a09eab7930af042f4251a3
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The guide covers command-line diagnostics, HTTP health checks, and uptime monitoring for the Gateway and its channels. [Primary source](https://docs.openclaw.ai/gateway/health)
- The Gateway treats a channel account as unhealthy when its durable inbound queue is unavailable, even if the transport connection still works. [Primary source](https://docs.openclaw.ai/gateway/health)

## Extracted text segment 2

- The Gateway documentation distinguishes HTTP liveness from readiness. The listener can report liveness while initial session metadata is still being prepared. [Primary source](https://docs.openclaw.ai/gateway/health)
- The Gateway documentation says a terminal shared-state admission failure makes both readiness endpoints return HTTP 503, including when a SQLite worker detects the failure after startup. [Primary source](https://docs.openclaw.ai/gateway/health)

## Extracted text segment 3

- The source reports that a healthy idle Gateway pauses its native event-loop delay histogram and publishes diagnostic observations every ten seconds. [Primary source](https://docs.openclaw.ai/gateway/health)
- The Gateway measures process CPU use in core equivalents by dividing total user and system CPU time across all its threads by elapsed wall time. [Primary source](https://docs.openclaw.ai/gateway/health)

## Extracted text segment 4

- A successful health RPC indicates that the Gateway produced a snapshot. [Primary source](https://docs.openclaw.ai/gateway/health)
- The ingress pressure report groups affected lanes by channel account and includes pending, claimed, and blocked counts. [Primary source](https://docs.openclaw.ai/gateway/health)
