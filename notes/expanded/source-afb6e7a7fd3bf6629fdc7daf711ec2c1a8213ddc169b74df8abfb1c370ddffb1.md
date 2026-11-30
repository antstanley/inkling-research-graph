---
type: Research Paper
title: "AllHands: Ask Me Anything on Large-scale Verbatim Feedback via Large Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2403.15157v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: b2fe16a27abe641477bba59ea453a04a00240cfb2640e2e8aa2f446d53a0770d
reviewed_chunks: 11
extracted_characters: 101986
source_id: source-afb6e7a7fd3bf6629fdc7daf711ec2c1a8213ddc169b74df8abfb1c370ddffb1
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2403.15157v2#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2403.15157v2#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2403.15157v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2403.15157v2#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2403.15157v2#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2403.15157v2#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2403.15157v2#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/2403.15157v2#page=7
  - id: finding-9
    resource: https://arxiv.org/pdf/2403.15157v2#page=8
  - id: finding-10
    resource: https://arxiv.org/pdf/2403.15157v2#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/2403.15157v2#page=10
  - id: finding-12
    resource: https://arxiv.org/pdf/2403.15157v2#page=10
  - id: finding-13
    resource: https://arxiv.org/pdf/2403.15157v2#page=10
  - id: finding-14
    resource: https://arxiv.org/pdf/2403.15157v2#page=12
  - id: finding-15
    resource: https://arxiv.org/pdf/2403.15157v2#page=12
  - id: finding-16
    resource: https://arxiv.org/pdf/2403.15157v2#page=13
  - id: finding-17
    resource: https://arxiv.org/pdf/2403.15157v2#page=15
  - id: finding-18
    resource: https://arxiv.org/pdf/2403.15157v2#page=15
  - id: finding-19
    resource: https://arxiv.org/pdf/2403.15157v2#page=16
  - id: finding-20
    resource: https://arxiv.org/pdf/2403.15157v2#page=17

---

# Findings

- AllHands uses large language models to classify verbatim feedback, summarize its topics, and answer users’ questions in natural language.[^finding-1]
- Across three feedback datasets, the authors report higher classification accuracy, more relevant and coherent topics, and correct, readable answers in multiple formats.[^finding-2]
- AllHands turns batches of unstructured feedback into structured records by adding labels or topics. Users can then ask natural language questions about the feedback and receive answers in multiple formats.[^finding-3]
- AllHands summarizes reviews as short topic phrases and incorporates human review to refine them. The authors describe the resulting topics as better aligned with the specified criteria.[^finding-4]
- The question answering component uses structured feedback to produce responses that can include tables, images, and natural language.[^finding-5]
- The authors evaluate feedback classification, abstractive topic modeling, and natural language question answering using GPT-3.5 and GPT-4.[^finding-6]
- The authors list 11,340 reviews in the public GoogleStoreApp dataset, 3,654 posts in the public ForumPost dataset, and 4,117 entries in the private multilingual MSearch dataset. They compare classification on the three labeled datasets against transformer baselines.[^finding-7]
- The authors evaluated AllHands for feedback classification on GoogleStoreApp, ForumPost, and MSearch, reserving 30% of each dataset for testing. They report that few-shot GPT-4 achieved the highest accuracy on all three datasets, at 85.7%, 86.0%, and 77.7%, respectively.[^finding-8]
- The authors compared AllHands with five abstractive topic modeling baselines across three feedback datasets. They report that AllHands generally produced more coherent topics and assigned fewer entries to the residual category. Human refinement improved topic modeling performance for both GPT variants.[^finding-9]
- The authors report that GPT-4 with human refinement achieved topic coherence scores of 0.046, 0.038, and 0.030 on GoogleStoreApp, ForumPost, and MSearch, respectively. The same configuration assigned 7%, 2%, and 11% of feedback to the residual category.[^finding-10]
- The authors evaluated natural language question answering on 90 questions across three feedback datasets, spanning analysis, visualization, and product suggestions. Ten human evaluators took part. The authors report overall GPT-4 scores of 4.21 for comprehensiveness, 4.35 for correctness, and 4.48 for readability on a five-point scale.[^finding-11]
- The authors evaluated how well AllHands answered natural language questions about three feedback datasets. They report average scores above 3 for both GPT versions across all datasets and dimensions, with GPT-4 scoring above 4 for comprehensiveness, correctness, and readability on every dataset.[^finding-12]
- The authors report that GPT-4 gave more comprehensive answers to analysis and visualization questions than to suggestion questions. Hard questions received lower comprehensiveness and correctness scores, while readability held up across difficulty levels.[^finding-13]
- AllHands was designed to classify large collections of verbatim feedback, summarize their topics, and answer questions in natural language. The authors report consistently strong performance in offline evaluations spanning different domains.[^finding-14]
- The authors limited the internal search-engine feedback dataset to the two most recent months. They identify that sampling window as a source of possible variation in the classification and topic modeling results.[^finding-15]
- Giarelis and colleagues conducted an experimental review comparing abstractive and extractive summarization. The citation gives no benchmark, test environment, or aggregate results.[^finding-16]
- AllHands evaluates natural-language analysis and visualization of large-scale feedback. The table caption names the GoogleStoreApp dataset, while the displayed questions refer to tweets.[^finding-17]
- Across the 25 fully scored rows shown in this chunk, the authors report scores ranging from 3.00 to 5.00 for comprehensiveness, 2.67 to 5.00 for correctness, and 4.00 to 5.00 for readability.[^finding-18]
- The ForumPost benchmark evaluates natural-language analysis, visualization, and suggestions based on forum feedback. Across its 30 queries, the authors report correctness scores ranging from 2.33 to 5.00 and readability scores ranging from 1.33 to 5.00.[^finding-19]
- The MSearch benchmark tests the same task types on search feedback. Across its 30 queries, the authors report correctness scores ranging from 1.00 to 5.00 and readability scores ranging from 2.00 to 5.00.[^finding-20]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 11 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2403.15157v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib95) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=87).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=3).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=5).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=7).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=7).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=8).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=10).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=10).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=10).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=12).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=12).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=13).
[^finding-17]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=15).
[^finding-18]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=15).
[^finding-19]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=16).
[^finding-20]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2403.15157v2#page=17).
