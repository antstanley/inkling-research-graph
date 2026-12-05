---
type: Research Paper
title: "AgentCF: Collaborative Learning with Autonomous Language Agents for Recommender Systems"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2310.09233v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 8f913b9006d9204cfe0fa359508849c53c01dc6b71a3f6c20b28feed9a872a27
reviewed_chunks: 12
extracted_characters: 111339
source_id: source-6ea8a36dbb990f1dcbb6a399de2a185b1be2b6558e89e8680e6bc123dad0fc8e
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2310.09233v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2310.09233v1#page=3
  - id: finding-3
    resource: https://arxiv.org/pdf/2310.09233v1#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2310.09233v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2310.09233v1#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2310.09233v1#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2310.09233v1#page=5
  - id: finding-8
    resource: https://arxiv.org/pdf/2310.09233v1#page=7
  - id: finding-9
    resource: https://arxiv.org/pdf/2310.09233v1#page=7
  - id: finding-10
    resource: https://arxiv.org/pdf/2310.09233v1#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/2310.09233v1#page=10
  - id: finding-12
    resource: https://arxiv.org/pdf/2310.09233v1#page=11
  - id: finding-13
    resource: https://arxiv.org/pdf/2310.09233v1#page=11
  - id: finding-14
    resource: https://arxiv.org/pdf/2310.09233v1#page=13
  - id: finding-15
    resource: https://arxiv.org/pdf/2310.09233v1#page=13
  - id: finding-16
    resource: https://arxiv.org/pdf/2310.09233v1#page=13
  - id: finding-17
    resource: https://arxiv.org/pdf/2310.09233v1#page=14
  - id: finding-18
    resource: https://arxiv.org/pdf/2310.09233v1#page=15
  - id: finding-19
    resource: https://arxiv.org/pdf/2310.09233v1#page=15
  - id: finding-20
    resource: https://arxiv.org/pdf/2310.09233v1#page=16
  - id: finding-21
    resource: https://arxiv.org/pdf/2310.09233v1#page=16

---

# Findings

- AgentCF models both users and items as language agents and learns from their interactions to capture how user tastes relate to item appeal.[^finding-1]
- User agents keep separate memories for current and past preferences. Item agents keep a single memory that combines their own characteristics with the preferences of their adopters.[^finding-2]
- Updating item memories allows the preferences of earlier adopters to influence later interactions with the same item.[^finding-3]
- The authors compare simulated choices with recorded behavior and use the feedback to revise agent memories while keeping the underlying language model fixed.[^finding-4]
- The authors report sampling a dense and a sparse subset from each of two Amazon review datasets, with 100 users in each subset.[^finding-5]
- The authors report that the basic AgentCF variant with optimized item agents scored higher at rank 10 on both dense datasets than the variant without item optimization.[^finding-6]
- The authors evaluated rankings by pairing each user's final recorded item with nine randomly sampled items and averaging results across three repetitions.[^finding-7]
- The authors report that about 95 percent of simulated user agents selected the correct item after collaborative reflection.[^finding-8]
- The authors observed that positive reviews increased simulated users’ willingness to buy and that agents trusted reviews from users with similar preferences.[^finding-9]
- AgentCF represents both users and items as language model agents and trains them together to capture relationships between users and items.[^finding-10]
- The authors use real users’ historical interactions to train the simulated agents and update their memories.[^finding-11]
- The authors report that the simulated histories averaged seven interactions, which let agents retain every past experience in long-term memory.[^finding-12]
- The authors sampled 100 users per dataset because language model API calls were costly and communication among agents was inefficient.[^finding-13]
- The authors report using 100 test user agents to examine whether reviews from other agents help them evaluate CDs they have yet to encounter.[^finding-14]
- The example listener seeks original and experimental classic rock. The item agent describes Brainwashed in terms of those preferences.[^finding-15]
- The simulated listener initially rejects Livonia, then says it would enjoy the album after a review describes its melodic and meaningful lyrics.[^finding-16]
- After discussing The Band Of Heathens with an agent that bought it, the prospective buyer says the lyrics and melodies make it worth trying.[^finding-17]
- The authors simulate an item cold start with only titles and categories, then compare how user agents rank items before and after their descriptions are refined using information from popular items.[^finding-18]
- The preference propagation example shows an interest in emotionally resonant music appearing in an album description, another listener profile, and a second album description.[^finding-19]
- The test agent rejects the draft ad for Yes I Am because it wants more specific information about the featured artists and tracks.[^finding-20]
- The test agent responds favorably to the revised ad, citing its emphasis on heartfelt lyrics, vocal performances, and a variety of musical styles.[^finding-21]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 12 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2310.09233v1. [Citing source 1](https://arxiv.org/html/2404.13501v1#bib.bib149) [Citing source 2](https://arxiv.org/pdf/2404.13501v1#page=37).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=2).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=3).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=3).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=5).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=5).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=7).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=7).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=9).
[^finding-11]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=10).
[^finding-12]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=11).
[^finding-13]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=11).
[^finding-14]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=13).
[^finding-15]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=13).
[^finding-16]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=13).
[^finding-17]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=14).
[^finding-18]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=15).
[^finding-19]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=15).
[^finding-20]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=16).
[^finding-21]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2310.09233v1#page=16).
