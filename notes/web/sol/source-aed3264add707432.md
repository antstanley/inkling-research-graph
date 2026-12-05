---
type: document
title: "Codex harness - OpenClaw"
resource: https://docs.openclaw.ai/plugins/codex-harness
description: Findings from the retrieved public document.
source_sha256: ca53d85f0fb9d77c45f9106a373f5eddd4ed1aa5291a9a9d0a26f346cd58b840
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The OpenClaw Codex plugin runs embedded OpenAI agent turns through the Codex app server. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)
- A dedicated worker thread handles local app server startup and standard I/O forwarding, keeping the Gateway event loop available during slow launches. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)

## Extracted text segment 2

- The source says the catalog stores reconstructible display rows and file fingerprints in OpenClaw’s SQLite database through plugin state. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)
- The source says a foreground fallback request shares a 20-read budget across search, exclusion filling, and nested reads, even across scheduler pauses. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)

## Extracted text segment 3

- OpenClaw extracts pasted text saved as a text attachment and includes it in the current turn as untrusted content, subject to file extraction limits. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)
- The source estimates a settled string payload ceiling of 473.566 MiB for 490 current rows when both the field and scan-path indexes are full. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)

## Extracted text segment 4

- OpenClaw pauses a run on sessions_yield and resumes work when the expected follow-up event arrives. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)
- OpenClaw retains completed native subagent results for delivery and retry, allowing the parent run to resume while delivery is pending. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)

## Extracted text segment 5

- OpenClaw retains successful Codex V1 submission receipts until it records the corresponding turns as assignments, supporting recovery after a yield or restart. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)
- The OpenClaw Codex plugin requires managed app-servers to run version 0.160.0 or later. [Primary source](https://docs.openclaw.ai/plugins/codex-harness)
