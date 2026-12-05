---
type: document
title: inkling-ikv research notes and prior art
resource: https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/RESEARCH_NOTES.md
description: Companion author's experiment results, prior-art comparison and proposed follow-up work.
---

The companion notes distinguish compressing the bytes stored per token, selecting pages during attention, and using fewer KV slots to represent source material. The reported experiments cover the first two mechanisms. Cross-file deduplication and learned distillation appear in the roadmap. The notes propose comparing several model architectures before generalizing the stitching behavior outside Inkling 2 Mini. The local 10M-token experiment recovered parts of all three target strings and recorded zero exact matches. [Pinned research notes](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/RESEARCH_NOTES.md)

## Prior art cited in the notes

- Cache quantization and key centering. [QuaRot](https://arxiv.org/abs/2404.00456) [SpinQuant](https://arxiv.org/abs/2405.16406) [QJL](https://arxiv.org/abs/2406.03482) [PolarQuant](https://arxiv.org/abs/2502.02617) [TurboQuant](https://arxiv.org/abs/2504.19874) [KIVI](https://arxiv.org/abs/2402.02750) [KVQuant](https://arxiv.org/abs/2401.18079)
- Offloading and consumer-hardware inference. [FlexGen](https://arxiv.org/abs/2303.06865) [Mixtral offloading](https://arxiv.org/abs/2312.17238) [MoE-Infinity](https://arxiv.org/abs/2401.14361) [PowerInfer](https://arxiv.org/abs/2312.12456)
- Sparse selection, eviction and paging. [Quest](https://arxiv.org/abs/2406.10774) [ShadowKV](https://arxiv.org/abs/2410.21465) [InfiniGen](https://arxiv.org/abs/2406.19707) [MagicPIG](https://arxiv.org/abs/2410.16179) [RetroInfer](https://arxiv.org/abs/2505.02922) [ArkVale](https://proceedings.neurips.cc/paper_files/paper/2024/hash/cd4b49379efac6e84186a3ffce108c37-Abstract.html)
- Context reuse and distillation. [Prompt Cache](https://arxiv.org/abs/2311.04934) [CacheBlend](https://arxiv.org/abs/2405.16444) [EPIC](https://arxiv.org/abs/2410.15332) [TurboRAG](https://arxiv.org/abs/2410.07590) [Block-Attention](https://arxiv.org/abs/2409.15355) [KVLink](https://arxiv.org/abs/2502.16002) [LMCache](https://arxiv.org/abs/2510.09665) [Cartridges](https://arxiv.org/abs/2506.06266)
- Multi-agent reuse. [KVComm](../papers/kvcomm.md) [TokenDance](../papers/tokendance.md)

## Proposed comparison sources

- Model documentation. [Llama 4](https://dev.meta.ai/llama/models/llama-4) [Command A](https://docs.cohere.com/v1/docs/command-a) [SmolLM3](https://huggingface.co/docs/transformers/model_doc/smollm3) [Gemma 3](https://arxiv.org/abs/2503.19786) [Qwen3](https://arxiv.org/abs/2505.09388)
- Benchmark material. [RULER](https://arxiv.org/abs/2404.06654) [LongBench v2](https://arxiv.org/abs/2412.15204) [RepoQA](https://arxiv.org/abs/2406.06025)
- The source also names SWE-file-QA without a link. Its exact referent is unverified. [Related SWE-QA benchmark](https://aclanthology.org/2026.findings-acl.402/)
