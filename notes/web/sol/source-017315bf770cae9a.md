---
type: document
title: "server: fix SSE and OpenAI compatibility for error messages when streaming by BenjaminBruenau · Pull Request #16109 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/16109
description: Findings from the retrieved public document.
source_sha256: 2879c77996b90ac1a183b608ccf7daa6bd23609bd4c2e0567e096341c78347fc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The fix improves Server-Sent Events compatibility by sending error messages in the data field. [Primary source](https://github.com/ggml-org/llama.cpp/pull/16109)
- The source reports that the fix lets OpenAI client libraries raise exceptions for streamed errors. [Primary source](https://github.com/ggml-org/llama.cpp/pull/16109)
