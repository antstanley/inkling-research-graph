---
okf_version: "0.2"
---

# Inkling research graph

Start with the two seed documents to trace the engine, its cartridge experiments and their research references. The crawl is in progress.

![Links among summarized works in the seed and academic bibliographies](graph/overview.svg)

Arrows connect sources to referenced works or documents they contain. The diagram shows recorded relationships with summaries at both ends. The [edge list](graph/citations.tsv) includes external targets and unresolved citations from the [paper bibliographies](notes/papers/frontier.md).

## Research article

- [Pre-processed KV cartridges & sparse paging](notes/article/inkling-ikv.md)

## Repository documents

- [inkling-ikv controlled benchmark matrix](notes/github/benchmark-matrix.md)
- [erisinky](notes/github/erisinky.md)
- [Shadow IKV serving design](notes/github/harness-design.md)
- [inkling-ikv](notes/github/inkling-ikv.md)
- [inkling-ikv research notes and prior art](notes/github/research-notes.md)
- [erisinky technical report](notes/github/technical-report.md)

## Research papers

- [Autellix: An Efficient Serving Engine for LLM Agents as General Programs](notes/papers/autellix.md)
- [CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion](notes/papers/cacheblend.md)
- [Cost-Efficient Large Language Model Serving for Multi-turn Conversations with CachedAttention](notes/papers/cachedattention.md)
- [CacheGen: KV Cache Compression and Streaming for Fast Large Language Model Serving](notes/papers/cachegen.md)
- [DroidSpeak: KV Cache Sharing for Cross-LLM Communication and Multi-LLM Serving](notes/papers/droidspeak.md)
- [EPIC: Efficient Position-Independent Caching for Serving Large Language Models](notes/papers/epic.md)
- [KVComm: Online Cross-context KV-cache Communication for Efficient LLM-based Multi-agent Systems](notes/papers/kvcomm.md)
- [KVLink: Accelerating Large Language Models via Efficient KV Cache Reuse](notes/papers/kvlink.md)
- [LMCache: An Efficient KV Cache Layer for Enterprise-Scale LLM Inference](notes/papers/lmcache.md)
- [LRAgent: Efficient KV Cache Sharing for Multi-LoRA LLM Agents](notes/papers/lragent.md)
- [Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](notes/papers/mooncake.md)
- [Efficient Memory Management for Large Language Model Serving with PagedAttention](notes/papers/pagedattention.md)
- [Prompt Cache: Modular Attention Reuse for Low-Latency Inference](notes/papers/prompt-cache.md)
- [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](notes/papers/sarathi-serve.md)
- [ScaleSim: Serving Large-Scale Multi-Agent Simulation with Invocation Distance-Based Memory Management](notes/papers/scalesim.md)
- [SGLang: Efficient Execution of Structured Language Model Programs](notes/papers/sglang.md)
- [TokenCake: A KV-Cache-centric Serving Framework for LLM-based Multi-Agent Applications](notes/papers/tokencake.md)
- [TokenDance: Scaling Multi-Agent LLM Serving via Collective KV Cache Sharing](notes/papers/tokendance.md)
