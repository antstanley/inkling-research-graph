---
type: document
title: "Streaming Tokens and Tools: Multi-Turn Agentic Harness Support in Dynamo"
resource: https://docs.nvidia.com/dynamo/v1.1.1/digest/agentic-harnesses.md
description: Findings from the retrieved public document.
source_sha256: 07429633b21a048056b1890cc16be72f4a87fa3af2dfccf504be6619bfb5348d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- On a Dynamo B200 deployment with a 52,000-token prompt, the source reports that removing the session-specific billing header before tokenization reduced time to first token from 912 ms to 169 ms. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/agentic-harnesses.md)
- Dynamo preserves the order of interleaved reasoning and tool calls across turns, keeping each reasoning span associated with the tool call it explains. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/agentic-harnesses.md)

## Extracted text segment 2

- The source reports that changing the reasoning content in the next-turn prefix increased time to first token from 167 ms to 322 ms in its B200 experiment. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/agentic-harnesses.md)
- Dynamo can send a typed server-sent event when a tool call is ready, allowing the harness to start execution before the response stream ends. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/digest/agentic-harnesses.md)
