---
type: Research Paper
title: "What matters when building vision-language models?"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2405.02246v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 951c11859ac8451135756401514657e1bfefaab777b67b1b1f2e7696dc087c69
reviewed_chunks: 10
extracted_characters: 85941
source_id: source-fa5f25bfca9fadfa409e39cb4b92364efdc8fdb4d5685aef276e02b3aaea1ba3
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2405.02246v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2405.02246v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2405.02246v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2405.02246v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2405.02246v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2405.02246v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2405.02246v1#page=9
  - id: finding-8
    resource: https://arxiv.org/pdf/2405.02246v1#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2405.02246v1#page=11
  - id: finding-10
    resource: https://arxiv.org/pdf/2405.02246v1#page=11
  - id: finding-11
    resource: https://arxiv.org/pdf/2405.02246v1#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/2405.02246v1#page=15
  - id: finding-13
    resource: https://arxiv.org/pdf/2405.02246v1#page=16
  - id: finding-14
    resource: https://arxiv.org/pdf/2405.02246v1#page=16
  - id: finding-15
    resource: https://arxiv.org/pdf/2405.02246v1#page=20
  - id: finding-16
    resource: https://arxiv.org/pdf/2405.02246v1#page=20
  - id: finding-17
    resource: https://arxiv.org/pdf/2405.02246v1#page=23
  - id: finding-18
    resource: https://arxiv.org/pdf/2405.02246v1#page=25
  - id: finding-19
    resource: https://arxiv.org/pdf/2405.02246v1#page=26

---

# Findings

- The authors compare architecture, pretrained backbones, data, and training methods to identify which design choices improve vision-language models.[^finding-1]
- The authors report that Idefics2 has eight billion parameters and matches models four times its size on some vision-language benchmarks.[^finding-2]
- The authors report that cross-attention scored higher with frozen backbones, while the fully autoregressive model scored higher when both architectures used low-rank adaptation.[^finding-3]
- The authors report that learned pooling reduced the number of visual tokens per image from 729 to 64 and raised the average benchmark score by 8.5 points.[^finding-4]
- The authors report that splitting images into crops increased inference cost and was particularly helpful on benchmarks that require reading text in images.[^finding-5]
- The authors report that Idefics2-base scored 57.9 on TextVQA with 64 visual tokens per image, compared with MM1 at 46.3 with 144 tokens.[^finding-6]
- The authors report that the same Idefics2 model scored 70.4 on TextVQA with 64 visual tokens per image and 73.0 with 320.[^finding-7]
- The authors report that participants in blind evaluations strongly preferred Idefics2-chatty to the instruction-tuned version in many interactions.[^finding-8]
- Chen and Wang describe PaLI as scaling language and image learning across more than 100 languages.[^finding-9]
- Cheng and colleagues introduce HiTab, a dataset of hierarchical tables for question answering and natural language generation.[^finding-10]
- Lau and colleagues describe a dataset of clinically generated questions and answers about radiology images.[^finding-11]
- Lu and colleagues introduce MathVista to evaluate how foundation models reason mathematically in visual contexts.[^finding-12]
- Masry and colleagues present ChartQA as a benchmark for answering questions about charts using visual and logical reasoning.[^finding-13]
- Mathew, Karatzas, and Jawahar introduce DocVQA, a dataset for visual question answering on document images.[^finding-14]
- The authors report that the fully autoregressive architecture performed better than the cross-attention architecture across the comparisons they ran.[^finding-15]
- The authors report that SigLIP-SO400M averaged 60.6 and EVA-CLIP-5B averaged 60.2, with the latter using 11 times as many parameters.[^finding-16]
- The authors caution that open-ended visual question answering benchmarks can mark semantically equivalent answers as incorrect when their wording differs from the reference.[^finding-17]
- The authors observed that the chat-optimized model could make hasty judgments about people based on visual cues and reinforce harmful stereotypes.[^finding-18]
- The authors identify the interaction between visual and language vulnerabilities as an emerging concern for vision-language models.[^finding-19]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 10 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2405.02246v1. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib523) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=98).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=5).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=9).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=11).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=11).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=13).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=15).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=16).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=16).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=20).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=20).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=23).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=25).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2405.02246v1#page=26).
