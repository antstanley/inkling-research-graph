---
type: document
title: "Server: try to refactor server.cpp by ngxson · Pull Request #5065 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/5065
description: Findings from the retrieved public document.
source_sha256: 566f648141789da6abc9575b828028ab59cadf17c4d1ac1df9c6c1f93ca90086
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The refactor wraps the task queue in llama_server_queue, which manages its own mutex. [Primary source](https://github.com/ggml-org/llama.cpp/pull/5065)
- The revised scheduler requeues deferred tasks only when a slot changes state. [Primary source](https://github.com/ggml-org/llama.cpp/pull/5065)

## Extracted text segment 2

- The author reports that the server continued sending task results after the client disconnected, while the cancellation task was still pending. [Primary source](https://github.com/ggml-org/llama.cpp/pull/5065)
- The author describes a revised request flow that allocates a task ID and registers it with the results queue before adding server tasks. [Primary source](https://github.com/ggml-org/llama.cpp/pull/5065)
