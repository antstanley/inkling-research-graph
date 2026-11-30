---
type: document
title: "端侧Llama.cpp-MUSA-M1000 | 摩尔线程文档中心"
resource: https://docs.mthreads.com/llama.cpp-musa-m1000/Llama.cpp-MUSA-M1000/
description: Findings from the retrieved public document.
source_sha256: 2882a9e6b532d30069bf1807ef8c3e965ce5d14d71d3eb7b69cab51aacddc6ae
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Llama.cpp-MUSA-M1000 adapts Llama.cpp to run large language model inference on Moore Threads GPUs. [Primary source](https://docs.mthreads.com/llama.cpp-musa-m1000/Llama.cpp-MUSA-M1000/)
- The backend uses ggml's abstraction to integrate MUSA compute while keeping GPU operators, video memory management, and runtime scheduling separate from the Llama.cpp core. [Primary source](https://docs.mthreads.com/llama.cpp-musa-m1000/Llama.cpp-MUSA-M1000/)
