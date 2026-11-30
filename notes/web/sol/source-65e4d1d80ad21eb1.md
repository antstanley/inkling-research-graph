---
type: document
title: "Team Pools | Cursor Docs Cursor Logo Cursor Logo"
resource: https://cursor.com/docs/cloud-agent/self-hosted/pool
description: Findings from the retrieved public document.
source_sha256: d6c72a170602eb4dd0b09d0c50dd95a72d766382182eda79e6e4aa9d908a55f2
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- A named pool queues requests until an available self-hosted worker claims them. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- Cursor runs inference and planning in its cloud and sends tool calls to workers for execution on company-managed infrastructure. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)

## Extracted text segment 2

- Cloud Agent worker pools remain registered and selectable after all their workers disconnect. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- Cloud Agent sessions assigned to a named pool run only on workers registered with that pool name. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)

## Extracted text segment 3

- The worker produces artifacts locally and uploads them to Cursor-managed storage over HTTPS. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- Cursor assigns queued agent requests to idle workers that the controller starts in advance. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)

## Extracted text segment 4

- Cursor worker hibernation preserves the workspace so an agent can resume a follow-up where it left off. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- Cursor's documentation says the worker connection defaults to a one-hour idle timeout. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)

## Extracted text segment 5

- Self-hosted workers connect to Cursor’s cloud over a persistent outbound HTTPS connection. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- Pool workers serve one agent at a time. Requests wait in the pool until a worker is available to claim them. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)

## Extracted text segment 6

- Requests to an any-repo pool are routed by pool name alone. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- A self-hosted worker pool remains registered and selectable after its last worker disconnects. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)

## Extracted text segment 7

- Cursor lets team admins set a default pool for self-hosted runs that specify neither a pool nor a machine. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- Cursor runs command-based MCP servers on the self-hosted worker and connects to HTTP-based MCP servers from its backend. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)

## Extracted text segment 8

- In warm mode, the controller starts idle workers before requests are claimed, and Cursor assigns queued agents to those workers. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- Hibernation lets a pool machine resume a follow-up with its existing workspace intact. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)

## Extracted text segment 9

- Custom Cloud Agents controllers monitor the request queue, claim pending requests, and start workers to handle them. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- Queue events are delivered on a best-effort basis, and a fresh queue listing corrects discrepancies in the controller’s view. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)

## Extracted text segment 10

- The source says each self-hosted worker should be sized for the repository it serves and the builds, tests, and tools its agents run. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
- Each pool worker handles one agent at a time, and adding workers increases the pool's capacity. [Primary source](https://cursor.com/docs/cloud-agent/self-hosted/pool)
