---
type: document
title: "Implement distributed tracing - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/distributed-tracing
description: Findings from the retrieved public document.
source_sha256: 56fef2fec4e3da3326f1c73208c9b8ea312d044225d64a1eb38fabdf3c5060f7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LangSmith links runs across services by propagating trace context in the langsmith-trace header. The optional baggage header carries metadata and tags. [Primary source](https://docs.langchain.com/langsmith/distributed-tracing)
- LangSmith recommends accepting distributed tracing headers only from trusted services and stripping them from untrusted inbound requests at the gateway or proxy. [Primary source](https://docs.langchain.com/langsmith/distributed-tracing)
