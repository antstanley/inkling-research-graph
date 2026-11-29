---
type: document
title: "Add backend sampler for penalties sampler by kmorennv · Pull Request #25262 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/25262
description: Findings from the retrieved public document.
source_sha256: cd26a392fca47b52b59ca8af3c261cf918cdf8a16d3e5826056f4e8865e07108
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The PR moves repeat, frequency, and presence penalty sampling to the GPU backend so subsequent samplers can also run on the GPU. [Primary source](https://github.com/ggml-org/llama.cpp/pull/25262)
- The PR reports that backend sampling increased gpt-oss-20b generation throughput by 7.59% on the Linux RTX 4000 SFF setup and 19.40% on the Windows 11 RTX 6000 Pro setup. [Primary source](https://github.com/ggml-org/llama.cpp/pull/25262)
