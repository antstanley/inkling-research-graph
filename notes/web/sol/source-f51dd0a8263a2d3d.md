---
type: document
title: "server: add presets (config) when using multiple models by ServeurpersoCom · Pull Request #17859 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/17859
description: Findings from the retrieved public document.
source_sha256: ce3ac0d5ab5c62f8b77279a29a389f15f08970211f1ae4b6e143e195e49c24a8
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- In llama-server router mode, each model can override settings through an INI preset and inherit router defaults for omitted settings. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17859)
- The PR reports testing local models and models defined in presets together in one router instance. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17859)

## Extracted text segment 2

- The llama.cpp refactor lets users select a custom preset file path with the --models-preset option. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17859)
- The llama-server startup log reports loading 35 presets from config.ini. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17859)

## Extracted text segment 3

- The discussion cites llama-router’s dependency on llama-server as a reason for combining them in one executable. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17859)
- A user reports that relative paths in the configuration resolve from the server process’s working directory. [Primary source](https://github.com/ggml-org/llama.cpp/pull/17859)
