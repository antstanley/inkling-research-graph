---
type: document
title: "args: refactor mlock/mmap/directio into load-mode by taronaeo · Pull Request #20834 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/20834
description: Findings from the retrieved public document.
source_sha256: 65bf04a910280745149d5f1b16969f976edecf2c2fbcace0acd69201d928535f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The refactor makes mlock, mmap, and direct I/O mutually exclusive choices under a single --load-mode option. [Primary source](https://github.com/ggml-org/llama.cpp/pull/20834)
- The pull request author added debug logging to verify that the refactored loading paths invoke the expected system calls. [Primary source](https://github.com/ggml-org/llama.cpp/pull/20834)

## Extracted text segment 2

- The llama.cpp pull request consolidates three mutually exclusive model-loading modes under a single --load-mode option. [Primary source](https://github.com/ggml-org/llama.cpp/pull/20834)
- The discussion confirms that selecting mlock through --load-mode enables memory mapping as well as memory locking. [Primary source](https://github.com/ggml-org/llama.cpp/pull/20834)
