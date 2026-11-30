---
type: Research Paper
title: "Token-Scaled Logit Distillation for Ternary Weight Generative Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2308.06744v4
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 02f862b192c2a69c14a5bfdda08381a84797c3a0e6643b59cbfa792abd46eccf
reviewed_chunks: 9
extracted_characters: 78207
source_id: source-a4f43364f8ad9ec82bedf285a629ba8da1ba53aa83ad6d64be620fa69dca66f6
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2308.06744v4#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2308.06744v4#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2308.06744v4#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2308.06744v4#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2308.06744v4#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2308.06744v4#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2308.06744v4#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/2308.06744v4#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/2308.06744v4#page=11
  - id: finding-10
    resource: https://arxiv.org/pdf/2308.06744v4#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/2308.06744v4#page=15
  - id: finding-12
    resource: https://arxiv.org/pdf/2308.06744v4#page=15
  - id: finding-13
    resource: https://arxiv.org/pdf/2308.06744v4#page=17
  - id: finding-14
    resource: https://arxiv.org/pdf/2308.06744v4#page=19
  - id: finding-15
    resource: https://arxiv.org/pdf/2308.06744v4#page=20
  - id: finding-16
    resource: https://arxiv.org/pdf/2308.06744v4#page=20
  - id: finding-17
    resource: https://arxiv.org/pdf/2308.06744v4#page=21

---

# Findings

- The authors introduce token-scaled logit distillation to reduce overfitting during quantization-aware training of generative language models with ternary weights.[^finding-1]
- The authors report a perplexity increase of less than 1.0 in their evaluation of ternary weight quantization-aware training for large generative language models.[^finding-2]
- The authors observe that quantization errors in decoder attention build up toward later tokens because causal attention draws on the current token and its predecessors.[^finding-3]
- The authors argue that quantization-aware training for decoders should account for the ground-truth loss available at each input token.[^finding-4]
- The authors observe overfitting when combining standard logit distillation with ground-truth loss. Their token-scaled method gives more weight to predictions where the teacher is less confident.[^finding-5]
- The authors report that token-scaled logit distillation yielded lower Penn Treebank perplexity than standard logit distillation for every GPT-2 and OPT model tested with ternary weights.[^finding-6]
- The authors report that channel-wise quantization reduced GPT-Neo perplexity from 30.60 to 19.27, with smaller gains for the GPT-2 and OPT variants in the same comparison.[^finding-7]
- The authors report that their 2-bit kernel ran individual matrix multiplications for the 175-billion-parameter model about 6.1 times as fast as the FP32 baseline on average.[^finding-8]
- The authors acknowledge funding from the Korean government through the National Research Foundation of Korea and from a development project funded by the Ministry of Science and ICT and Gwangju Metropolitan City.[^finding-9]
- The references include research on how four-bit quantization affects language model latency, how it combines with other methods, and where it fails.[^finding-10]
- The authors report that TSLD used the same GPU memory as logit distillation and achieved nearly identical training speeds in the GPT-2 and OPT configurations they tested.[^finding-11]
- The authors observed low- and high-confidence regions in token predictions from OPT-6.7B, LLaMA-7B, and LLaMA-2-7B. The distinction persisted at both input lengths tested for LLaMA-2-7B.[^finding-12]
- The authors report that the linear modules in OPT had relatively uniform weight ranges across output channels. LLaMA and GPT-Neo showed more variation across channels and benefited more from channel-wise quantization.[^finding-13]
- The authors report that layer-to-layer distillation with classification-token logits achieved the highest scores among the quantized BERT-base variants on all four GLUE tasks tested.[^finding-14]
- The authors evaluate arithmetic reasoning on GSM8K by examining whether generated responses contain sound reasoning and accurate calculations.[^finding-15]
- The authors report that their method achieved higher GSM8K accuracy than logit distillation alone. In the examples they discuss, the baseline produced plausible text with errors in the reasoning or calculations.[^finding-16]
- The authors compare arithmetic reasoning outputs from different ternary weight quantization methods for OPT-6.7B. In the towing example, their method matches the reference answer of 54 cars, while QuantGPT reports 36.[^finding-17]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2308.06744v4 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2402.09748v1#page=42).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=5).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=10).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=10).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=11).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=12).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=15).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=15).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=17).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=19).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=20).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=20).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2308.06744v4#page=21).
