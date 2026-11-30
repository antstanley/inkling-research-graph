---
type: Research Paper
title: "DecoderLens: Layerwise Interpretation of Encoder-Decoder Transformers"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2310.03686v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 1d2d06c4bceb3ff94fdb8ef711a22375b15015f07fec745c3e5ab74deba4ae59
reviewed_chunks: 8
extracted_characters: 71447
source_id: source-f73e48dd8ca1acc38e14443058aeab356ab0964d0fb4bb4eeb07da30d77ffbed
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2310.03686v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2310.03686v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2310.03686v2#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2310.03686v2#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2310.03686v2#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2310.03686v2#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2310.03686v2#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/2310.03686v2#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/2310.03686v2#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/2310.03686v2#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/2310.03686v2#page=12
  - id: finding-12
    resource: https://arxiv.org/pdf/2310.03686v2#page=12
  - id: finding-13
    resource: https://arxiv.org/pdf/2310.03686v2#page=13
  - id: finding-14
    resource: https://arxiv.org/pdf/2310.03686v2#page=14
  - id: finding-15
    resource: https://arxiv.org/pdf/2310.03686v2#page=16
  - id: finding-16
    resource: https://arxiv.org/pdf/2310.03686v2#page=15

---

# Findings

- DecoderLens uses the model’s existing decoder to turn intermediate encoder representations into readable outputs without additional training.[^finding-1]
- The authors report that middle encoder layers in Whisper and NLLB can already produce close approximations of correct transcriptions and translations.[^finding-2]
- The authors report that intermediate layers outperformed the final layer on capitalized country prompts in all three Flan-T5 sizes. The final layer was most accurate on lowercased prompts.[^finding-3]
- The authors report that their propositional logic model produced valid assignments for unseen formulas with 93 percent accuracy.[^finding-4]
- The authors found that nearly all incorrect outputs on the logic validation set kept the expected format, although many included variables absent from the input.[^finding-5]
- The authors found that the third encoder layer could solve simple conjunctions. Formulas with exclusive disjunction led it to produce local approximations.[^finding-6]
- The authors report frequent repetition across translation directions in the first half of the NLLB encoder. Repetition fell toward reference levels around the same layers where translation quality improved most.[^finding-7]
- The authors’ word error rate results suggest that Whisper encodes the information needed for transcription in earlier layers than it does for speech translation.[^finding-8]
- The authors report that DecoderLens sometimes produced hallucinated or empty predictions in early encoder layers. They attribute this to differences between early and final layer representations.[^finding-9]
- The authors explain that DecoderLens offers an overview of encoder capabilities while leaving open which attention heads or MLP units solve a given subtask.[^finding-10]
- The bibliography cites Saphra and Lopez for work that uses SVCCA to study how language models change during training.[^finding-11]
- The bibliography cites Qi and colleagues for Stanza, a Python toolkit for natural language processing across many languages.[^finding-12]
- The authors report that layer 3 produced the most local solutions in each of the three propositional logic datasets shown.[^finding-13]
- In the authors’ French to English example, the second layer places four thousand people in a city, while the final layer captures the reference’s scale of more than four million and identifies the funeral in Rome.[^finding-14]
- The authors plot average word error rates for Whisper-base and Whisper-small across encoder depths for both transcription and translation.[^finding-15]
- In the authors’ Dutch to English example about an animal’s plumage, the final layer retains the chestnut color and pale or carotenoid underside but calls the plumage a disguise.[^finding-16]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 8 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2310.03686v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2405.00208v3#bib.bib219).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=7).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=12).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=12).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=13).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=14).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=16).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2310.03686v2#page=15).
