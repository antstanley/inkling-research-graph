---
type: document
title: Pre-processed KV cartridges & sparse paging
resource: https://eriskii.net/research/inkling-ikv
description: Eris's report on reusing file-level KV caches and extending sparse attention in the Inkling 2 Mini inference engine.
---

# Pre-processed KV cartridges & sparse paging

Eris, November 27, 2026. This project report describes two independent optimizations for local Inkling 2 Mini inference on Apple silicon. File-level KV cartridges avoid repeating prefill on unchanged files. Sparse paging reduces the memory and bandwidth costs of attention as the context grows.

## How the two techniques work

- **File-level cache reuse.** Inkling 2 Mini uses 40 local-attention layers with a 1,024-token window and eight global-attention layers without rotary positional embeddings (RoPE). The global keys can therefore be moved to a different position without re-rotating them. Earlier content can still influence the states, which makes direct reuse approximate. The harness validates file content before use and can fall back to normal prefill. End-of-file slices can reuse the saved local state. Long mid-file slices rebuild the state near the right boundary.
- **Sparse attention and storage.** The engine compresses KV pages with Walsh–Hadamard rotation and quantization, and spills cold pages to SSD. During generation it scores lightweight page sketches against the current query, attends in detail to the selected pages and the recent context, and can represent unselected pages with centroids. Repeating selection per generated token lets the model retrieve different pages as it reasons.

## Reported measurements and limits

- A single coding task tested across nine configurations showed a 54× ingestion speedup for one shared 46.4k-token read against the sparse raw-prefill control. End-to-end results depended on the agent trajectory. The fastest cartridge run finished in 366.4 seconds and scored 5/6, while the all-4-bit cartridge run finished in 488.1 seconds and scored 6/6. The dense and sparse raw-prefill controls took 402.3 and 467.7 seconds respectively.
- In the read-only document benchmark, matching the cartridge and live-cache 4-bit formats reduced accumulated read wait to 9.35 seconds, compared with 84.96 seconds for the dense control and 128.64 seconds for the sparse control. The cartridge answer scored 89/100, compared with 94 and 93 for those controls. The runs read different numbers of files.
- At 1 million tokens, sparse paging retrieved all three needles verbatim with background centroids disabled. At 10.49 million tokens, the true page ranked first at all three tested depths, but none of the generated answers matched verbatim. The article reports 5.21 GiB RAM and roughly 5 tokens per second with centroids enabled at that length, and about 8 tokens per second with centroids disabled. The haystack repeated chunks from roughly 131k unique source tokens, so these results give limited evidence about unconstrained 10M-token workloads.
- The author reports attribution errors from repeated low-bit quantization and poor separation of similar stitched log files. Cartridges also cost roughly 5.3–8.3 KiB per token on disk. Cross-model generalization to other hybrid local/global architectures remains a proposal.

## Direct references

- KVCOMM estimates changes to shared KV states caused by different prefixes using an online pool of examples. The Inkling experiment reported little additional benefit from this correction in its test configuration. [KVCOMM](https://arxiv.org/abs/2510.12872)
- TokenDance amortizes cache reuse across synchronized agents and stores sparse per-agent differences from a shared copy. It inspired the cache-sharing comparison in the article. [TokenDance](https://arxiv.org/abs/2604.03143)
- Erisinky is the companion Rust and Metal inference engine for Inkling 2 Mini and includes the implementation and benchmark material. [Erisinky](https://github.com/Eriskii/erisinky)

The article also mentions CacheBlend, EPIC, TurboRAG, Block-Attention, Quest and RULER by name when comparing related approaches or describing benchmarks.
