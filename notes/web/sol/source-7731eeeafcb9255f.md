---
type: document
title: "Discover usage patterns and failure modes with Insights - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/insights
description: Findings from the retrieved public document.
source_sha256: a33c8a6c2d42b4599aeb2e3cf021ed319f9dc40d8ef3c69c7e0e7e493edee842
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- LangSmith Insights builds categories from recent agent traces, then assigns sampled incoming conversations to categories and subcategories. [Primary source](https://docs.langchain.com/langsmith/insights)
- The LangSmith documentation says that Insights charts count categorized traces and use those counts to show category trends. [Primary source](https://docs.langchain.com/langsmith/insights)

## Extracted text segment 2

- Insights calls the summarization model and the categorization model once each for every sampled conversation. [Primary source](https://docs.langchain.com/langsmith/insights)
- Insights assigns each trace to the single best-fitting category even if the match is approximate. [Primary source](https://docs.langchain.com/langsmith/insights)
