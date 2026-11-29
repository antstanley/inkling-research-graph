---
type: Research Paper
title: "A Short Study on Compressing Decoder-Based Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2110.08460v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 31d3a9b489c1f57b8b2d910f964d595b3003e31ed294c572ea6c5cc1896ce8ec
reviewed_chunks: 3
extracted_characters: 27981
source_id: source-6097ffc66ab7eb4cfaeebcf760dfaea1f09dfec623837c27becc444bbcb59682
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2110.08460v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2110.08460v1#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2110.08460v1#page=6
  - id: finding-4
    resource: https://arxiv.org/pdf/2110.08460v1#page=9
  - id: finding-5
    resource: https://arxiv.org/pdf/2110.08460v1#page=10

---

# Findings

- The authors report that their compressed GPT-2 model took less time to pretrain than DistilGPT-2 and could perform better after fine-tuning on downstream tasks.[^finding-1]
- The authors report that MATE-KD achieved the highest average GLUE development score among the four distillation methods they tested, scoring 78.5 compared with 77.1 for vanilla distillation.[^finding-2]
- The authors report that cleaning OpenWebText cut pretraining time from 49 to 42 hours for their pseudo-uniform model. The cleaned-data model also improved on four of the six reported SuperGLUE tasks.[^finding-3]
- The authors report that pseudo-uniform initialization yielded the lowest Wikitext103 test perplexity among the layer selection strategies evaluated for each GPT-2 model size in the appendix.[^finding-4]
- The authors report that selecting layers from the bottom half of the teacher consistently yielded lower Wikitext103 test perplexity than selecting from the top half across the four GPT-2 model sizes shown.[^finding-5]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 3 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2110.08460v1. [Citing source 1](https://arxiv.org/pdf/2402.09748v1#page=38).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2110.08460v1#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2110.08460v1#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2110.08460v1#page=6).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2110.08460v1#page=9).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2110.08460v1#page=10).
