---
type: Research Paper
title: "Two-Pass Low Latency End-to-End Spoken Language Understanding"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2207.06670v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 56a7f3ad6fa5c7f4362fd8ab860250076355829ceab8042b3a9648ef1a6856ff
reviewed_chunks: 4
extracted_characters: 29727
source_id: source-128540e082dd5789a0ae4dcdb9d8d3ed6e1ecafb1df9f0a6cf8aca723399a3ff
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2207.06670v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2207.06670v2#page=3
  - id: finding-3
    resource: https://arxiv.org/pdf/2207.06670v2#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2207.06670v2#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2207.06670v2#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2207.06670v2#page=5

---

# Findings

- The authors developed a two-pass system to improve how end-to-end spoken language models recognize intent in unfamiliar phrasings. It makes an early prediction from audio and can refine it using acoustic and language cues. On the Fluent Speech Commands Challenge Utterance Set, the authors report a 2.1 percentage point gain in intent classification accuracy at the same speed as the single-pass acoustic baseline.[^finding-1]
- With full audio and automatically generated transcripts, the authors report that their best model raised intent accuracy from 78.5% to 82.3% on the Fluent Speech Commands Challenge Utterance Set and from 86.3% to 86.6% on SLURP.[^finding-2]
- The system used a short audio segment for its initial prediction and reserved full-audio refinement for low-confidence cases. The authors report 80.6% intent accuracy on the Fluent Speech Commands Challenge Utterance Set and faster predictions on average than using the second pass for every utterance.[^finding-3]
- The authors report similar intent accuracy across both passes when transcript word error rate was below 5%, which covered nearly 47% of the Fluent Speech Commands unseen-utterance set. The second pass helped more when transcript error rates were high, with a similar pattern on SLURP.[^finding-4]
- The cited GigaSpeech work describes a speech recognition corpus spanning multiple domains. Its authors report 10,000 hours of transcribed audio.[^finding-5]
- The cited SpecAugment work presents a data augmentation method for training automatic speech recognition systems.[^finding-6]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 4 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2207.06670v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2410.18908v6#page=26).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2207.06670v2#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2207.06670v2#page=3).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2207.06670v2#page=4).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2207.06670v2#page=4).
[^finding-5]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2207.06670v2#page=5).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2207.06670v2#page=5).
