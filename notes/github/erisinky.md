---
type: document
title: erisinky
resource: https://github.com/Eriskii/erisinky/tree/4be5bed685e937e4cb6f0143bb17afa5cb51a763
description: Rust and Metal inference engine for Inkling 2 Mini on Apple silicon.
---

The pinned repository describes a local Rust and Metal 4 engine that memory-maps GGUF weights. It combines dense inference with a sparse KV cache that compresses older entries, selects relevant pages during decoding, and can tier colder pages to disk. The engine source is GPL-3.0-or-later. The model weights have their own terms. [Pinned README](https://github.com/Eriskii/erisinky/blob/4be5bed685e937e4cb6f0143bb17afa5cb51a763/README.md)

The author reports 63 tokens per second for greedy decode at short context and 2,200 tokens per second for prefill of a roughly 2,400-token prompt on an M5 Pro with 48 GB. These are two workloads on one hardware and weight configuration. The vendor lists a 1M-token context window. The author's 10M-token experiment is a sparse retrieval stress test with three needle placements and reports partial needle recovery. [Engine benchmarks](https://github.com/Eriskii/erisinky/blob/4be5bed685e937e4cb6f0143bb17afa5cb51a763/README.md#benchmarks) [Vendor model card](https://thinkingmachines.ai/model-card/inkling-2-mini/)

- [Companion cartridge and agent harness](inkling-ikv.md)
- [Author's sparse paging and cartridge experiments](../article/inkling-ikv.md)
- [Engine technical report](technical-report.md)
- [GGUF format specification](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md)
- [llama.cpp reference engine](https://github.com/ggml-org/llama.cpp)
