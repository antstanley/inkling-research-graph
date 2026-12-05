---
type: document
title: "Cost tracking - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/cost-tracking
description: Findings from the retrieved public document.
source_sha256: 92b817d79f21e0995779ec24266bb7ca5ac12709bda224f000dd7cce0367a90a
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- LangSmith calculates LLM call costs from token counts and model prices. [Primary source](https://docs.langchain.com/langsmith/cost-tracking)
- The LangSmith project stats panel totals token usage and spending across all traces in a project. [Primary source](https://docs.langchain.com/langsmith/cost-tracking)

## Extracted text segment 2

- LangSmith calculates token costs by looking up per-token prices by model name and applying them to token counts. [Primary source](https://docs.langchain.com/langsmith/cost-tracking)
- LangSmith supports stepwise pricing by default for Gemini 2.5 Pro Preview and Gemini 2.5 Pro. [Primary source](https://docs.langchain.com/langsmith/cost-tracking)

## Extracted text segment 3

- LangSmith supports reporting costs for non-LLM runs, including tool calls. [Primary source](https://docs.langchain.com/langsmith/cost-tracking)
- A traced function can report its cost by including total_cost in the usage_metadata it returns. [Primary source](https://docs.langchain.com/langsmith/cost-tracking)
