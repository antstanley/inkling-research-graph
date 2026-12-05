---
type: Research Paper
title: "Revisiting the poverty of the stimulus: hierarchical generalization without a hierarchical bias in recurrent neural networks"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1802.09091v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 68b5f3b9d7221dff9324e6f2df1a746ff9c2bb644fbd8a243252ac065fa85272
reviewed_chunks: 6
extracted_characters: 47910
source_id: source-916ca078eedd4d830498f60faafc72a38ffabd47bbc6612fd680b06f6aa5dde0
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1802.09091v3#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/1802.09091v3#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1802.09091v3#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/1802.09091v3#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/1802.09091v3#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/1802.09091v3#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/1802.09091v3#page=6
  - id: finding-8
    resource: https://arxiv.org/pdf/1802.09091v3#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/1802.09091v3#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/1802.09091v3#page=10
  - id: finding-11
    resource: https://arxiv.org/pdf/1802.09091v3#page=10

---

# Findings

- The authors report that one of the six recurrent neural network architectures consistently learned to form questions based on sentence structure without an explicit hierarchical constraint.[^finding-1]
- The authors report that adding subject-verb agreement to the input made hierarchical generalization more likely.[^finding-2]
- The authors report that all six architectures selected the main auxiliary more often when trained on the fragment with subject-verb agreement.[^finding-3]
- The authors report that the GRU with attention was the only architecture with a strong preference for selecting the main auxiliary, and that accuracy varied across random initializations.[^finding-4]
- The authors found that classifiers could recover the main auxiliary from the GRU with attention but performed poorly at recovering the fourth word and subject noun. They suggest that the network's ability to disregard linear information may help explain its generalization.[^finding-5]
- The authors report that some common network errors resembled errors made by children learning English. The networks also frequently made an error that an earlier study of children did not observe.[^finding-6]
- Botvinick and Plaut modeled how short-term memory retains the order of items in a sequence using a recurrent neural network.[^finding-7]
- The authors report that the LSTM with attention scored 99.8 percent on exact word match in the agreement language test set and 13.3 percent on the generalization set.[^finding-8]
- The authors used linear classifiers to probe whether sentence encodings preserved information about the main auxiliary, the fourth word, and the subject noun.[^finding-9]
- One output repeats the subject noun yak inside the relative clause, where the input describes the yak applauding newts.[^finding-10]
- In the vulture example, the output retains the verb entertain but changes the sentence and omits the clause about comforting walruses.[^finding-11]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 6 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 1802.09091v3 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2206.04615v3#page=77).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=6).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=10).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=10).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=10).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1802.09091v3#page=10).
