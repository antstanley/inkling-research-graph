---
type: Research Paper
title: "End-to-End Synthetic Data Generation for Domain Adaptation of Question Answering Systems"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2010.06028v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: b56cad56a68bce3403b6b97702870f23fb3927b36343bc56d5c06b33b06f69ae
reviewed_chunks: 8
extracted_characters: 67708
source_id: source-d4bbcabde3b6e3d2c95d1e7b4c525ed1f7be67a6925db3fcd1c8a0e67a296c48
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2010.06028v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2010.06028v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2010.06028v1#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2010.06028v1#page=3
  - id: finding-5
    resource: https://arxiv.org/pdf/2010.06028v1#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2010.06028v1#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2010.06028v1#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/2010.06028v1#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/2010.06028v1#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/2010.06028v1#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/2010.06028v1#page=12
  - id: finding-12
    resource: https://arxiv.org/pdf/2010.06028v1#page=12
  - id: finding-13
    resource: https://arxiv.org/pdf/2010.06028v1#page=14
  - id: finding-14
    resource: https://arxiv.org/pdf/2010.06028v1#page=14
  - id: finding-15
    resource: https://arxiv.org/pdf/2010.06028v1#page=16

---

# Findings

- The authors propose a single encoder-decoder model that generates both questions and answers for training reading comprehension systems.[^finding-1]
- The authors report that their two-step model improved the Natural Questions baseline by more than eight exact-match points and more than seven F1 points.[^finding-2]
- The authors report that they discarded 10 to 15 percent of generated question-answer pairs because the answers did not appear in the source passage.[^finding-3]
- The authors propose using model likelihood to rank generated question-answer pairs, avoiding the cost of running a separate reading comprehension model over the generated data.[^finding-4]
- The authors used SQuAD 1.1 to train their generators and evaluated domain adaptation on Natural Questions, NewsQA, BioASQ, and DuoRC.[^finding-5]
- The authors report that their largest exact-match and F1 gains were 8.5 and 7.5 points on Natural Questions. The corresponding gains on NewsQA were 5.5 and 4.5 points.[^finding-6]
- The authors report that combining synthetic examples from all four domains with labeled SQuAD data improved SQuAD exact match by 3.8 points and F1 by 2.7 points.[^finding-7]
- The authors observed a strong correlation between answer likelihood and average F1 across groups of generated examples. They also found that individual likelihood scores were noisy.[^finding-8]
- The authors report that training RoBERTa-large on synthetic question-answer pairs improved Natural Questions performance by up to 5.8 points in exact match and 3.4 points in F1.[^finding-9]
- The authors found that their synthetic questions covered a range of topics in the target domains, but the question types remained limited to those seen in SQuAD.[^finding-10]
- The authors report that adding QAGen2S samples generated from IMDb movie plots improved SQuAD development-set scores by about 3.1 points in exact match and 2.2 points in F1.[^finding-11]
- The authors describe Natural Questions as having less word-sequence overlap between questions and annotated answers than SQuAD.[^finding-12]
- The authors report that QGen selected answer spans containing HTML tags in a Natural Questions table example, while QAGen2S generated mostly correct question-answer pairs for that example.[^finding-13]
- The authors show that beam search repeatedly generated variants of the same population question, while the sampled outputs covered more topics and included some incorrect pairs.[^finding-14]
- The authors show that QAGen2S recovered facts about the Tampa Bay Lightning from a table, including the founding year and head coach. One generated question asked for a team but supplied the name of an arena.[^finding-15]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 8 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=7).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=12).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=12).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=14).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=14).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2010.06028v1#page=16).
