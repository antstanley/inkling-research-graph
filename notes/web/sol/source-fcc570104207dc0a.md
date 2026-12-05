---
type: document
title: "Custom instrumentation - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/annotate-code
description: Findings from the retrieved public document.
source_sha256: 3e79f7c32095a219676767c211e0ddbf1ec768eeed2af54f5d6932739b9ddee3
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- LangSmith automatically records traced functions called within another traced function as child runs. [Primary source](https://docs.langchain.com/langsmith/annotate-code)
- The Python trace context manager lets developers trace a specific block of code and control the trace's recorded inputs, outputs, and other attributes. [Primary source](https://docs.langchain.com/langsmith/annotate-code)

## Extracted text segment 2

- LangSmith assigns random run IDs by default and accepts custom IDs to correlate runs with records in external systems. [Primary source](https://docs.langchain.com/langsmith/annotate-code)
- LangSmith submits traces in a background thread. Standalone SDK clients can flush pending traces before the process exits. [Primary source](https://docs.langchain.com/langsmith/annotate-code)
