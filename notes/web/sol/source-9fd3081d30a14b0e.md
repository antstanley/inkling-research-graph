---
type: document
title: "Feature Request: Add watchdog with force-kill timeout for hung child processes in router mode · Issue #18237 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/issues/18237
description: Findings from the retrieved public document.
source_sha256: 1c616501f73231249c59d28e602a4613232fee5d8e3373c3120a552cf7de929e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report says the router’s monitoring thread can wait indefinitely for an unresponsive child process to exit. [Primary source](https://github.com/ggml-org/llama.cpp/issues/18237)
- The report proposes a watchdog with a configurable timeout to help the router recover from unresponsive child processes. [Primary source](https://github.com/ggml-org/llama.cpp/issues/18237)
