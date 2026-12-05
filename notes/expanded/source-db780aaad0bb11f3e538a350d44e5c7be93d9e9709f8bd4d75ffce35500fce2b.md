---
type: Research Paper
title: "Large Language Models for Generative Recommendation: A Survey and Visionary Discussions"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2309.01157v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 1d1c084bf13e5874d46bc92ecd99395424d60064caae3048e8dc1404e2bc2406
reviewed_chunks: 7
extracted_characters: 64021
source_id: source-db780aaad0bb11f3e538a350d44e5c7be93d9e9709f8bd4d75ffce35500fce2b
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2309.01157v2#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2309.01157v2#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2309.01157v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2309.01157v2#page=3
  - id: finding-5
    resource: https://arxiv.org/pdf/2309.01157v2#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2309.01157v2#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2309.01157v2#page=6
  - id: finding-8
    resource: https://arxiv.org/pdf/2309.01157v2#page=7
  - id: finding-9
    resource: https://arxiv.org/pdf/2309.01157v2#page=8
  - id: finding-10
    resource: https://arxiv.org/pdf/2309.01157v2#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/2309.01157v2#page=10
  - id: finding-12
    resource: https://arxiv.org/pdf/2309.01157v2#page=10
  - id: finding-13
    resource: https://arxiv.org/pdf/2309.01157v2#page=14

---

# Findings

- The survey defines generative recommendation as directly producing recommendations or related content without scoring every candidate individually.[^finding-1]
- The authors define an identifier as a token sequence that uniquely identifies a user or item. An item title can serve as its identifier when it is unique.[^finding-2]
- The survey explains that item descriptions can be costly to generate and difficult to match exactly. Names can also be ambiguous when unrelated items share them.[^finding-3]
- The authors review indexing methods that let similar users or items share some identifier tokens while preserving a unique sequence for each entity.[^finding-4]
- Sequential recommendation uses the order of past interactions to predict which item a user is likely to interact with next.[^finding-5]
- The authors suggest that concise review summaries can help users assess an unfamiliar item and that combining several reviews could capture different opinions.[^finding-6]
- The authors cite research arguing that evaluation metrics for conversational recommendation give too much weight to matching annotated responses or recommendations.[^finding-7]
- The survey warns that generative recommenders can suggest items that do not exist and discusses indexing and retrieval as ways to keep suggestions tied to the catalog.[^finding-8]
- The survey identifies user control over recommendation explanations and item attributes as an open challenge. A language model can still suggest items outside the user's requested price range.[^finding-9]
- The authors suggest that language models could ease the cold-start problem by using item descriptions and other metadata when interaction histories are sparse.[^finding-10]
- Geng and colleagues study how visualization can improve personalized explanations for recommendations.[^finding-11]
- Hou and colleagues investigate whether large language models can rank recommendations in a zero-shot setting.[^finding-12]
- A cited work by Yuhui Zhang and colleagues addresses how language models are evaluated as recommender systems and considers their limitations.[^finding-13]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 7 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2309.01157v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2404.13501v1#bib.bib50) [Citing source 2](https://arxiv.org/pdf/2404.13501v1#page=31).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=6).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=7).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=8).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=10).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=10).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2309.01157v2#page=14).
