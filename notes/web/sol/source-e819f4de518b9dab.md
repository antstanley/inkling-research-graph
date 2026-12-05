---
type: document
title: "Compaction - OpenClaw"
resource: https://docs.openclaw.ai/concepts/compaction
description: Findings from the retrieved public document.
source_sha256: d0d6830d51357dbca9c75e0e46304cdb442dc9e69d716976c27b22521fd63c2d
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- OpenClaw summarizes older messages as the conversation nears the model’s context limit so the chat can continue. [Primary source](https://docs.openclaw.ai/concepts/compaction)
- OpenClaw adjusts the compaction boundary when needed to keep assistant tool calls with their matching results. [Primary source](https://docs.openclaw.ai/concepts/compaction)

## Extracted text segment 2

- OpenClaw uses a bounded client summarizer when the input is too large for the Responses compact endpoint. [Primary source](https://docs.openclaw.ai/concepts/compaction)
- When choosing how much recent history to retain during automatic client-side compaction, OpenClaw accounts for the system prompt, tool schemas, pending input, and reserved output space. [Primary source](https://docs.openclaw.ai/concepts/compaction)

## Extracted text segment 3

- The source states that client-side compaction caps its persisted summary at 16,000 characters by default, including preserved recent turns. [Primary source](https://docs.openclaw.ai/concepts/compaction)
- If byte-triggered compaction is declined or leaves history over the limit, OpenClaw continues with a bounded view of recent history and keeps tool calls paired with their results. [Primary source](https://docs.openclaw.ai/concepts/compaction)

## Extracted text segment 4

- OpenClaw falls back to client-side summarization when a compaction endpoint fails. [Primary source](https://docs.openclaw.ai/concepts/compaction)
- OpenClaw saves compaction summaries of older conversation history in the session transcript. Pruning trims tool results in memory for the current request. [Primary source](https://docs.openclaw.ai/concepts/compaction)
