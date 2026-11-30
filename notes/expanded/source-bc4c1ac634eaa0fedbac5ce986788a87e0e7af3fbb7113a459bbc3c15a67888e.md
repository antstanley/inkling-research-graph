---
type: Research Paper
title: "Few-Shot Bot: Prompt-Based Learning for Dialogue Systems"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2110.08118v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 3ba721a112e4fd1fa3fc8bb4f8f73eb89c06c918a0088043e21fddb73728a383
reviewed_chunks: 11
extracted_characters: 101242
source_id: source-bc4c1ac634eaa0fedbac5ce986788a87e0e7af3fbb7113a459bbc3c15a67888e
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2110.08118v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2110.08118v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2110.08118v1#page=6
  - id: finding-4
    resource: https://arxiv.org/pdf/2110.08118v1#page=8
  - id: finding-5
    resource: https://arxiv.org/pdf/2110.08118v1#page=11
  - id: finding-6
    resource: https://arxiv.org/pdf/2110.08118v1#page=11
  - id: finding-7
    resource: https://arxiv.org/pdf/2110.08118v1#page=13
  - id: finding-8
    resource: https://arxiv.org/pdf/2110.08118v1#page=13
  - id: finding-9
    resource: https://arxiv.org/pdf/2110.08118v1#page=16
  - id: finding-10
    resource: https://arxiv.org/pdf/2110.08118v1#page=16
  - id: finding-11
    resource: https://arxiv.org/pdf/2110.08118v1#page=20
  - id: finding-12
    resource: https://arxiv.org/pdf/2110.08118v1#page=21
  - id: finding-13
    resource: https://arxiv.org/pdf/2110.08118v1#page=23
  - id: finding-14
    resource: https://arxiv.org/pdf/2110.08118v1#page=25
  - id: finding-15
    resource: https://arxiv.org/pdf/2110.08118v1#page=27
  - id: finding-16
    resource: https://arxiv.org/pdf/2110.08118v1#page=29
  - id: finding-17
    resource: https://arxiv.org/pdf/2110.08118v1#page=31
  - id: finding-18
    resource: https://arxiv.org/pdf/2110.08118v1#page=33
  - id: finding-19
    resource: https://arxiv.org/pdf/2110.08118v1#page=36
  - id: finding-20
    resource: https://arxiv.org/pdf/2110.08118v1#page=39
  - id: finding-21
    resource: https://arxiv.org/pdf/2110.08118v1#page=41
  - id: finding-22
    resource: https://arxiv.org/pdf/2110.08118v1#page=53

---

# Findings

- The authors report that GPT-J-6B performed competitively with fully trained dialogue models when given a few examples without additional training.[^finding-1]
- The Few-Shot Bot uses dialogue history to select a conversational skill and can draw on retrieved information to generate a response.[^finding-2]
- The benchmark covers both response generation and conversational parsing across casual, task-oriented, and knowledge-grounded dialogue.[^finding-3]
- The prompt-based skill selector classifies dialogue histories by task without a separate training step.[^finding-4]
- The authors report that GPT-J with six billion parameters consistently outperformed the smaller models in their experiments.[^finding-5]
- The authors report that additional examples generally improved performance, while a single example worked best on several knowledge-grounded dialogue tasks.[^finding-6]
- On Wizard of Wikipedia, the authors report that the six-billion-parameter model performed best with one example and that scores declined as examples were added.[^finding-7]
- The Image Chat experiments used generated captions to give the language model textual context about each image.[^finding-8]
- On DailyDialogue, the authors report that the 6B FSB with one or six examples achieved lower perplexity than DDD and NS+MR, while scoring one point below DDD on F1.[^finding-9]
- On Stanford Multidomain Dialogue, the authors report that FSB with eight examples achieved the highest entity F1 score for weather among the models compared, with weaker results in navigation and calendar.[^finding-10]
- The authors report that RoBERTa Base achieved the highest skill selection accuracy and F1 score with six examples, reaching 84.46 percent accuracy and an F1 score of 84.09.[^finding-11]
- The authors report that 80.78 percent of FSB responses to offensive language were classified as positive in their sentiment analysis.[^finding-12]
- The authors relied on automated evaluation and cite budget constraints for the absence of a human study, which they identify as a limit on the reliability of their results.[^finding-13]
- The authors benchmarked language models of different sizes on nine response generation tasks and five conversational parsing tasks.[^finding-14]
- The references include a study by Dinan and colleagues on mitigating gender bias in dialogue generation.[^finding-15]
- The references describe DailyDialogue as a manually labeled dataset of multi-turn dialogue.[^finding-16]
- The bibliography cites OpenDialKG, which explores explainable conversational reasoning using knowledge graphs.[^finding-17]
- The bibliography cites a study that evaluates whether conversational agents can combine multiple dialogue skills.[^finding-18]
- The authors include a figure comparing model size with evaluation metrics on DailyDialogue.[^finding-19]
- The Image Chat example shows how a scene featuring horses can serve as the basis for responses in different conversational styles.[^finding-20]
- The Multi-Session Chat parsing example shows how the model turns a conversational remark about going to the gym into a concise statement of a user preference.[^finding-21]
- The authors provide separate figures comparing model size with evaluation metrics for Wizard of Wikipedia and Wizard of Internet parsing.[^finding-22]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 11 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2110.08118v1. [Citing source 1](https://arxiv.org/pdf/2206.04615v3#page=76).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=6).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=8).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=11).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=11).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=13).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=13).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=16).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=16).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=20).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=21).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=23).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=25).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=27).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=29).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=31).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=33).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=36).
[^finding-20]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=39).
[^finding-21]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=41).
[^finding-22]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2110.08118v1#page=53).
