---
type: document
title: "Fix multi GPU on multiple amd architectures with rocblas_initialize() by YellowRoseCx · Pull Request #5 · SlyEcho/llama.cpp · GitHub"
resource: https://github.com/SlyEcho/llama.cpp/pull/5
description: Findings from the retrieved public document.
source_sha256: f8415cf6c2bf8510958879b7eebabee5d8001088e04f85cc8cc006997da7cad2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The author reports that a small change let an AMD 6800 XT and Vega 64 run together with LowVRAM enabled. [Primary source](https://github.com/SlyEcho/llama.cpp/pull/5)
- In a local test with the VRAM scratch buffer disabled, the author reports successfully placing all 43 layers and both the key and value caches on the GPUs. [Primary source](https://github.com/SlyEcho/llama.cpp/pull/5)
