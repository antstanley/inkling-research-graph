---
type: Research Paper
title: "What Does it Mean for a Language Model to Preserve Privacy?"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2202.05520v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: d3332a0a85da692a0f67529f139601186001c07acf3f1e4dc1e1b8a90d0be3a8
reviewed_chunks: 9
extracted_characters: 81814
source_id: source-f914ddca2adfc39a18bf019c12d17ec95dbdfe6cbc1e0c5ef6cfee42da339db5
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2202.05520v2#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2202.05520v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2202.05520v2#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2202.05520v2#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2202.05520v2#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2202.05520v2#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2202.05520v2#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2202.05520v2#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2202.05520v2#page=11
  - id: finding-10
    resource: https://arxiv.org/pdf/2202.05520v2#page=11
  - id: finding-11
    resource: https://arxiv.org/pdf/2202.05520v2#page=12
  - id: finding-12
    resource: https://arxiv.org/pdf/2202.05520v2#page=13
  - id: finding-13
    resource: https://arxiv.org/pdf/2202.05520v2#page=14
  - id: finding-14
    resource: https://arxiv.org/pdf/2202.05520v2#page=17
  - id: finding-15
    resource: https://arxiv.org/pdf/2202.05520v2#page=20
  - id: finding-16
    resource: https://arxiv.org/pdf/2202.05520v2#page=20

---

# Findings

- The authors define privacy through contextual integrity. Information should remain within the context in which people originally expected it to be shared, and public availability alone does not establish that it was intended for broad reuse.[^finding-1]
- The authors argue that sanitization recognizes only a small share of private information in text. They say differential privacy offers meaningful protection when the protected records are clearly defined and map to the information people want to keep private.[^finding-2]
- The authors distinguish the risk of revealing whether a particular record was used in training from the risk of exposing the contents of a training record. They attribute both risks to model memorization.[^finding-3]
- The authors define privacy-preserving disclosure by which information can be shared, under what circumstances, and with whom. They argue that empirical evaluations alone cannot establish that a model fully preserves privacy.[^finding-4]
- Contextual integrity evaluates whether information sharing is appropriate by considering the data subject, sender, recipient, information type, and rules governing transmission. A change in any one of these can change the expectation of privacy.[^finding-5]
- The authors explain that sensitive information can be expressed in many ways and can remain private after repeated sharing. Removing duplicate text can leave distinct passages that convey the same sensitive information.[^finding-6]
- The authors argue that the group privy to a secret varies by context and can change over time. Information about one person can appear in material written by many people, which complicates defining whose records a differential privacy guarantee must cover.[^finding-7]
- The authors argue that static training datasets become less useful for interpreting language as meanings and expectations change. They also observe that text alone often gives models too little social context to judge whether disclosure is appropriate.[^finding-8]
- The authors frame privacy around who receives information and in what context. They argue that sanitization is most useful for information with a stable format because sensitive meaning in free-form text can depend on context.[^finding-9]
- Differential privacy limits how much adding or removing a record can affect the distribution of outputs. The authors argue that defining a record is difficult for language data because sensitive information can span multiple contributions.[^finding-10]
- The authors distinguish the formal protection of one user's contribution from the privacy of information shared across contributors. They note that differential privacy guarantees weaken as group size grows, while the sensitivity of the information still depends on context.[^finding-11]
- The authors argue that publicly accessible text can carry expectations about how it will be used. They also identify limits to individual consent when people cannot anticipate downstream uses or when the information concerns several contributors.[^finding-12]
- The authors argue that informed consent requires understanding how data will be stored, processed, and disseminated. They view training on material intended for public use and keeping personalization local to the user as a promising way to reduce privacy risks.[^finding-13]
- User-level privacy treats all records contributed by one person as a single unit of protection. The bibliography distinguishes passive and active threat models involving access to model internals in centralized and federated learning. The cited preprint entry gives no study results or reported limitations.[^finding-14]
- The bibliography cites Daniel J. Solove’s taxonomy of privacy and Sabine Trepte’s model of privacy and communication on social media.[^finding-15]
- The bibliography identifies embedding leakage and unintended memorization in federated learning as privacy risks. The citations give research topics without reporting measurements or study limitations.[^finding-16]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2202.05520v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=167).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=11).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=11).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=12).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=13).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=14).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=17).
[^finding-15]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=20).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2202.05520v2#page=20).
