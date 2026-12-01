---
type: Research Paper
title: "A Convolutional Neural Network for Modelling Sentences"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1404.2188v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices."
source_sha256: 9e86164c76c0608c7d0202831d0df40addafe6ccbf4d5f49afc36bed8c910282
reviewed_chunks: 5
extracted_characters: 46231
source_id: source-ddbdbd2fa63d607f7c98c6b7a4a0a0711aa9fdae1c5cace6040d411a8620f4e5
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1404.2188v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1404.2188v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1404.2188v1#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/1404.2188v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/1404.2188v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/1404.2188v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/1404.2188v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/1404.2188v1#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/1404.2188v1#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/1404.2188v1#page=9

---

# Findings

- The authors describe a convolutional sentence model that uses dynamic pooling to handle variable-length inputs and capture relationships between nearby or distant phrases.[^finding-1]
- The authors report that their model reduced Twitter sentiment prediction error by more than 25 percent relative to the strongest unigram and bigram baseline.[^finding-2]
- Wide convolution gives the filter access to words at the sentence boundaries and produces a nonempty result even when the sentence is shorter than the filter.[^finding-3]
- Dynamic k-max pooling varies how many high activations it retains according to sentence length and layer depth. The retained activations stay in their original order.[^finding-4]
- The convolution and pooling layers induce a directed acyclic feature graph that can connect features from distant parts of a sentence.[^finding-5]
- The authors report 86.8 percent accuracy for binary movie-review sentiment prediction and 48.5 percent for fine-grained sentiment prediction.[^finding-6]
- The authors report 93.0 percent accuracy on six-way TREC question classification using unsupervised word vectors and the labeled questions in the training set.[^finding-7]
- The authors identify first-layer feature detectors that respond to positive and negative sentiment as well as words that negate or intensify it.[^finding-8]
- The authors describe a convolutional neural network whose feature graph can capture relationships among words across spans of varying lengths.[^finding-9]
- The authors report strong performance on question and sentiment classification without using external features from parsers or other resources.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The citing preprint identifies Kalchbrenner, Grefenstette and Blunsom and gives bare arXiv 1404.2188. The arXiv record has a single April 2014 release. The June ACL proceedings version has its own record. [PDF bibliography 1](https://arxiv.org/pdf/1602.02410v2#page=10).

**Bibliography.** 38 entries appear on physical pages 10–11. The recognized text on physical page 10 prints the original Dropout preprint identifier and the exact IEEE document recognition article. [Reviewed bibliography](https://arxiv.org/pdf/1404.2188v1#page=10).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1404.2188v1#page=9).
