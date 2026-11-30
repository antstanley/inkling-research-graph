---
type: Research Paper
title: "SpeechAlign: Aligning Speech Generation to Human Preferences"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2404.05600v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 5a1ac5de83971dd1fcdcb77661b3c759b13cebbc10d655c3db22c5a1fe476281
reviewed_chunks: 5
extracted_characters: 39846
source_id: source-31b7a7529f46f7ed210dddebf3eefb39ec3a55de06d1fbf26c09d60127f0fc2a
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2404.05600v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2404.05600v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2404.05600v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2404.05600v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2404.05600v1#page=8
  - id: finding-6
    resource: https://arxiv.org/pdf/2404.05600v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2404.05600v1#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/2404.05600v1#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/2404.05600v1#page=12

---

# Findings

- The authors report that several SpeechAlign variants outperformed the supervised baseline in side-by-side evaluations on LibriSpeech and VCTK.[^finding-1]
- The authors identify disagreement among annotators and the difficulty of scaling up preference collection as limitations of direct human feedback.[^finding-2]
- In 100 pairwise comparisons, the authors report that listeners preferred speech reconstructed from reference codec tokens in 71 percent of cases, tied in 21 percent, and preferred speech reconstructed from synthetic tokens in 8 percent. The ratings combined speech quality and voice similarity.[^finding-3]
- The authors report word error rates of 5.9 percent for speech reconstructed from reference tokens and 7.2 percent for speech reconstructed from synthetic tokens.[^finding-4]
- The authors report that six evaluators rated each comparison and could indicate a tie. The third iteration of direct preference optimization had a higher listener win rate than the first.[^finding-5]
- Across ten evaluations per model, the authors report that third-iteration word error rates fell from baseline values of 7.2 to 6.0 percent on LibriSpeech and from 8.8 to 7.9 percent on VCTK. Increasing the preference dataset from 50,000 to 250,000 pairs yielded no further gains in the data-size experiment.[^finding-6]
- The authors note that overall preference labels can obscure differences in sound quality, rhythm, and timbre. They suggest that more detailed ratings collected directly from listeners could better capture these dimensions.[^finding-7]
- The authors identify a remaining mismatch between training and inference in the codec decoder. They leave preference optimization for the decoder to future work.[^finding-8]
- The references cover related work on speech generation and audio modeling. This chunk provides no speech-quality evaluation methods, aggregate preference results, or study limitations.[^finding-9]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2404.05600v1. [Citing source 1](https://arxiv.org/pdf/2410.18908v6#page=29).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2404.05600v1#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2404.05600v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2404.05600v1#page=5).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2404.05600v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.05600v1#page=8).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.05600v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.05600v1#page=10).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.05600v1#page=10).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2404.05600v1#page=12).
