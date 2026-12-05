---
type: document
title: "Trace LangChain agents (Python and JS/TS) - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/trace-with-langchain
description: Findings from the retrieved public document.
source_sha256: 1bc0d1114c147d96cc8a658e9f7e2c1a726c72313b5fcbf1e4db28830f79b003
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- LangSmith routes LangChain traces to a registered agent and environment, with per-request routing available through an agent address. [Primary source](https://docs.langchain.com/langsmith/trace-with-langchain)
- Python and JavaScript/TypeScript can trace selected LangChain invocations through a LangChainTracer callback. Python also supports the tracing_context context manager. [Primary source](https://docs.langchain.com/langsmith/trace-with-langchain)
- Child runnables inherit metadata and tags attached to a parent runnable through configuration or invocation parameters. [Primary source](https://docs.langchain.com/langsmith/trace-with-langchain)

## Extracted text segment 2

- A caller can assign a run ID when invoking a LangChain object and use that ID to look up the run in LangSmith. [Primary source](https://docs.langchain.com/langsmith/trace-with-langchain)
- LangChain Python submits traces in a background thread, so a process can exit before all traces reach LangSmith. Python and JavaScript both provide methods to wait for submission. [Primary source](https://docs.langchain.com/langsmith/trace-with-langchain)
- LangSmith supports distributed tracing with LangChain Python, linking spans across services and agents. [Primary source](https://docs.langchain.com/langsmith/trace-with-langchain)
