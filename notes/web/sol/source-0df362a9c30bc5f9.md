---
type: document
title: "server: add auto-sleep after N seconds of idle by ngxson · Pull Request #18228 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/18228
description: Findings from the retrieved public document.
source_sha256: 4eda828bbf423292e9e2b69ee7f0892fdf263b452ab01c2841446ef005bcd8c2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The server enters sleep mode after a configurable idle period and automatically reloads the model when a new task arrives. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18228)
- In one test, the source reports that resident memory fell to 442 MB and GPU memory fell to 733 MB when the server entered sleep mode. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18228)
