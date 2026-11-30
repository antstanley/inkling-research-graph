---
type: document
title: "Durable AI agent with Gemini and Temporal"
resource: https://aistudio.google.com/docs/temporal-example.md
description: Findings from the retrieved public document.
source_sha256: 2219473b0660c311fdf5a195c1fddb67278b589db12106e94f0c8b18c07c8b00
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The tutorial uses the Gemini API for agent reasoning and Temporal to persist model calls and tool invocations. [Primary source](https://aistudio.google.com/docs/temporal-example.md)
- The agent can look up weather alerts and geolocate IP addresses, repeating its reasoning loop until it has enough information to answer. [Primary source](https://aistudio.google.com/docs/temporal-example.md)

## Extracted text segment 2

- The tutorial describes how Temporal automatically retries the Gemini API Activity during a network outage. [Primary source](https://aistudio.google.com/docs/temporal-example.md)
- After a worker restart, Temporal replays recorded results for completed model calls and tool invocations, then resumes the durable timer. [Primary source](https://aistudio.google.com/docs/temporal-example.md)
