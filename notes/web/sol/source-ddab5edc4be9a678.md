---
type: document
title: "Plugin runtime Gateway and nodes - OpenClaw"
resource: https://docs.openclaw.ai/plugins/sdk-runtime/gateway-and-nodes
description: Findings from the retrieved public document.
source_sha256: c0e51afb9c57bb3d44020dbef8ce92b8e71ab45d8a205085271e90bfa92c1bff
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Gateway provides a scheduler to both plugin service API versions. [Primary source](https://docs.openclaw.ai/plugins/sdk-runtime/gateway-and-nodes)
- Stopping a scheduled job waits for any callback from that job that is still running. [Primary source](https://docs.openclaw.ai/plugins/sdk-runtime/gateway-and-nodes)

## Extracted text segment 2

- The Gateway rechecks the original access grant when recovering a deferred shared publication. [Primary source](https://docs.openclaw.ai/plugins/sdk-runtime/gateway-and-nodes)
- The documentation says session message previews are limited to 400 characters. [Primary source](https://docs.openclaw.ai/plugins/sdk-runtime/gateway-and-nodes)

## Extracted text segment 3

- OpenClaw divides binary messages into ordered 8 KiB fragments for transport and delivers complete Uint8Array messages to callers. [Primary source](https://docs.openclaw.ai/plugins/sdk-runtime/gateway-and-nodes)
- The Gateway forwards cancellation to the paired node, where command handlers can stop in-flight work and release local resources. [Primary source](https://docs.openclaw.ai/plugins/sdk-runtime/gateway-and-nodes)

## Extracted text segment 4

- A matching configuration change causes the Gateway to restart the service with the updated configuration. [Primary source](https://docs.openclaw.ai/plugins/sdk-runtime/gateway-and-nodes)
- OpenClaw calls a service's stop hook at most once per startup attempt. [Primary source](https://docs.openclaw.ai/plugins/sdk-runtime/gateway-and-nodes)
