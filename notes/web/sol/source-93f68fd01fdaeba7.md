---
type: document
title: "SvelteKit-based WebUI by allozaur · Pull Request #14839 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/14839
description: Findings from the retrieved public document.
source_sha256: 5fc0f38279e1ed24bf5aca549dd7c7d0aa12fa7e9bef30a445d3ddb7b80c522d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The pull request rewrites the llama.cpp web interface in SvelteKit, replacing React while preserving compatibility with the llama.cpp server API. [Primary source](https://github.com/ggml-org/llama.cpp/pull/14839)
- The new interface represents conversation branches as a tree of parent and child messages. [Primary source](https://github.com/ggml-org/llama.cpp/pull/14839)

## Extracted text segment 2

- The database schema automatically migrates existing conversations into a tree structure that supports branching. [Primary source](https://github.com/ggml-org/llama.cpp/pull/14839)
- The testing setup uses Playwright for end-to-end checks of complete user journeys. [Primary source](https://github.com/ggml-org/llama.cpp/pull/14839)
