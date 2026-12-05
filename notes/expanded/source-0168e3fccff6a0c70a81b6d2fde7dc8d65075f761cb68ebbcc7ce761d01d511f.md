---
type: Research Paper
title: "Analyzing Individual Neurons in Pre-trained Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2010.02695v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: e8e99d899692de173853a1e5526b22e475d54f103853ad22311af7e83ee29484
reviewed_chunks: 6
extracted_characters: 54119
source_id: source-0168e3fccff6a0c70a81b6d2fde7dc8d65075f761cb68ebbcc7ce761d01d511f
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2010.02695v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2010.02695v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2010.02695v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2010.02695v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2010.02695v1#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2010.02695v1#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2010.02695v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2010.02695v1#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/2010.02695v1#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2010.02695v1#page=10
  - id: finding-11
    resource: https://arxiv.org/pdf/2010.02695v1#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/2010.02695v1#page=14

---

# Findings

- The authors report that a small subset of neurons could match the accuracy of the full representation on linguistic tasks. Predicting morphology generally required fewer neurons than predicting syntax.[^finding-1]
- The authors found that BERT distributed linguistic information more broadly, while XLNet tended to use distinct sets of neurons and layers for different linguistic properties.[^finding-2]
- The authors report that the top 400 neurons, roughly 4 percent of the features in both BERT and XLNet, matched full-model probing accuracy closely on part-of-speech and semantic tagging.[^finding-3]
- The authors report that syntactic chunking and CCG supertagging required larger neuron subsets to approach full-model accuracy. CCG supertagging required 2,365 neurons in T-ELMo.[^finding-4]
- The authors found that probes using selected neurons had higher selectivity than probes using all neurons. They interpreted the larger gap between linguistic and control task accuracy as evidence of less memorization.[^finding-5]
- The authors found that lower layers generally supplied the most relevant neurons for morphology and word semantics, while later layers contributed most to syntactic supertagging. BERT showed a broader distribution across layers.[^finding-6]
- The authors found that neurons associated with the foreign-word tag tended to cluster in late layers, while those associated with adjectives and locations clustered in lower layers.[^finding-7]
- The authors found that top-ranked XLNet neurons tended to specialize in individual linguistic properties, while other architectures shared more top-ranked neurons across properties.[^finding-8]
- The bibliography cites Dalvi and colleagues’ study of individual neurons in deep language models and their later work on redundancy in pretrained transformers.[^finding-9]
- The bibliography cites Hewitt and Liang’s work on using control tasks to interpret linguistic probes.[^finding-10]
- The authors report that feature extraction and the search for hyperparameters and minimal neuron sets took 12 hours on average, ranging from 3 hours for part-of-speech tagging with ELMo to 18 hours for CCG supertagging with BERT.[^finding-11]
- The authors report that some linguistic tags were captured by a small set of neurons, while others were distributed across a larger set.[^finding-12]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 6 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The verified primary bibliography identifies this source. The arXiv history contains one revision, 2010.02695v1, which is the exact PDF reviewed here. [Citing bibliography](https://arxiv.org/pdf/2207.13243v6#page=14) [arXiv record](https://arxiv.org/abs/2010.02695v1).

**Bibliography.** The archive retains 43 entries on physical pages 10–12. The bibliography ends on physical page 12. The Hockenmaier and Vig entries cross page boundaries. [PDF bibliography](https://arxiv.org/pdf/2010.02695v1#page=10).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=10).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=10).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=13).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2010.02695v1#page=14).
