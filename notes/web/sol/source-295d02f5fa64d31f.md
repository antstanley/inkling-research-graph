---
type: document
title: "Enable Intel AMX acceleration while in CPU/GPU hybrid with new \"--amx\" toggle. by Gadflyii · Pull Request #16310 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/16310
description: Findings from the retrieved public document.
source_sha256: 3fdad2e5ce66406d1b6222e775eabc57d1d7bd15bb9c9e186010cec7df8aff32
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The --no-host toggle keeps the extra buffer type available when a GPU is present, enabling AMX operations during hybrid CPU and GPU inference. [Primary source](https://github.com/ggml-org/llama.cpp/pull/16310)
- In the reported benchmark, enabling --no-host increased prompt evaluation throughput from 119.54 to 255.18 tokens per second. [Primary source](https://github.com/ggml-org/llama.cpp/pull/16310)
