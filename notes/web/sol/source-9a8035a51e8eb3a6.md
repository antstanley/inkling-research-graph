---
type: document
title: "Adding --direct-io flag for model loading by JTischbein · Pull Request #18166 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/18166
description: Findings from the retrieved public document.
source_sha256: 9b96626a57b7836d65b5cb479b214a13621e00439a5cb403a7ec3dd25e72f661
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The PR makes Direct I/O the default for model loading and falls back to memory mapping when Direct I/O is unavailable. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18166)
- A user reported that disabling Direct I/O restored Kimi-K2 generation from about 4 to 7–8 tokens per second on a dual Xeon Gold 6248 NUMA system. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18166)

## Extracted text segment 2

- The source reports that the PR's tensor layout increased RAM-to-GPU transfer throughput from 4.7 to 12.7 GB/s on an RTX 6000 Ada. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18166)
- The source reports that the break-even batch size for GPU offload dropped from roughly 2,500 tokens to 650 tokens. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18166)
