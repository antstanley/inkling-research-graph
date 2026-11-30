---
type: Research Paper
title: "Improving Technical \"How-to\" Query Accuracy with Automated Search Results Verification and Reranking"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2404.08860v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: db887040de7cd35a9d099ae323fdb07a5b21a6e4591d4213dbdf6ab1a8a091b5
reviewed_chunks: 7
extracted_characters: 61046
source_id: source-147f47783a19e24ffdad0a5634abd27ae6ccacd31bf09cf0bb6626fc31da781c
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2404.08860v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2404.08860v1#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2404.08860v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2404.08860v1#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2404.08860v1#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2404.08860v1#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2404.08860v1#page=9
  - id: finding-8
    resource: https://arxiv.org/pdf/2404.08860v1#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2404.08860v1#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2404.08860v1#page=11
  - id: finding-11
    resource: https://arxiv.org/pdf/2404.08860v1#page=12

---

# Findings

- The authors developed MagicWand to verify technical how-to search results in a controlled Android environment. They report that using the verification outcomes to rerank results improved the quality of the top-ranked results.[^finding-1]
- The proposed system grounds extracted guidance in the source page to reduce hallucinations and uses device-specific verification outcomes to refine search rankings.[^finding-2]
- The authors designed reranking models that combine textual relevance with visual signals from task execution, including an estimate of task completion.[^finding-3]
- The authors report that the WeWeb evaluation dataset covers 17 Android apps. They used it to measure the system's end-to-end accuracy.[^finding-4]
- In manual Android verification, the authors report that annotators labeled 168 pages successful and found at least one successful page for 64 queries.[^finding-5]
- The authors report that the LambdaLoss transformer reranker achieved top-result precision of 23.35 percent, compared with 11.38 percent for the Google baseline. Three learned rerankers significantly improved this metric.[^finding-6]
- The authors report that grounding extracted content in the source page reduced false positives from 953 to 303. It also reduced the number of relevant pages with at least partial extraction from 142 to 96.[^finding-7]
- The authors found that the learned reranker outperformed a simple ranking rule based on predicted task completion.[^finding-8]
- The authors report that reranking software help results using verified task completeness alongside conventional relevance and authority signals improved on their Google baseline.[^finding-9]
- The bibliography cites Groundhog, a research tool for automated accessibility evaluation of mobile apps.[^finding-10]
- The bibliography cites PLAtE, a large-scale dataset for studying content extraction from web pages organized as lists.[^finding-11]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The title and byline identify 2404.08860v1 among the revisions available to the citing edition. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib472) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=96).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=4).
[^finding-3]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=5).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=6).
[^finding-5]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=7).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=8).
[^finding-7]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=9).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=9).
[^finding-9]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=10).
[^finding-10]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=11).
[^finding-11]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2404.08860v1#page=12).
