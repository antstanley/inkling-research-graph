---
type: Research Paper
title: "A Multitask, Multilingual, Multimodal Evaluation of ChatGPT on Reasoning, Hallucination, and Interactivity"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2302.04023v4
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 2a9dce9b97bdd226a1da5c76322dbf622db01341b43db85d0e9f060620f65df8
reviewed_chunks: 18
extracted_characters: 168021
source_id: source-4db2d89f0618a956f5beb33b153bac4ca6acc8d0add1f724dd40e09f18d0cc16
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2302.04023v4#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2302.04023v4#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2302.04023v4#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2302.04023v4#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2302.04023v4#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2302.04023v4#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2302.04023v4#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/2302.04023v4#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2302.04023v4#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/2302.04023v4#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/2302.04023v4#page=11
  - id: finding-12
    resource: https://arxiv.org/pdf/2302.04023v4#page=14
  - id: finding-13
    resource: https://arxiv.org/pdf/2302.04023v4#page=15
  - id: finding-14
    resource: https://arxiv.org/pdf/2302.04023v4#page=19
  - id: finding-15
    resource: https://arxiv.org/pdf/2302.04023v4#page=19
  - id: finding-16
    resource: https://arxiv.org/pdf/2302.04023v4#page=20
  - id: finding-17
    resource: https://arxiv.org/pdf/2302.04023v4#page=20
  - id: finding-18
    resource: https://arxiv.org/pdf/2302.04023v4#page=21
  - id: finding-19
    resource: https://arxiv.org/pdf/2302.04023v4#page=21
  - id: finding-20
    resource: https://arxiv.org/pdf/2302.04023v4#page=25
  - id: finding-21
    resource: https://arxiv.org/pdf/2302.04023v4#page=27
  - id: finding-22
    resource: https://arxiv.org/pdf/2302.04023v4#page=29
  - id: finding-23
    resource: https://arxiv.org/pdf/2302.04023v4#page=29
  - id: finding-24
    resource: https://arxiv.org/pdf/2302.04023v4#page=31
  - id: finding-25
    resource: https://arxiv.org/pdf/2302.04023v4#page=31
  - id: finding-26
    resource: https://arxiv.org/pdf/2302.04023v4#page=34
  - id: finding-27
    resource: https://arxiv.org/pdf/2302.04023v4#page=35
  - id: finding-28
    resource: https://arxiv.org/pdf/2302.04023v4#page=35
  - id: finding-29
    resource: https://arxiv.org/pdf/2302.04023v4#page=36
  - id: finding-30
    resource: https://arxiv.org/pdf/2302.04023v4#page=40
  - id: finding-31
    resource: https://arxiv.org/pdf/2302.04023v4#page=41
  - id: finding-32
    resource: https://arxiv.org/pdf/2302.04023v4#page=45

---

# Findings

- The authors report that the December 2022 version of ChatGPT outperformed published zero-shot baselines on 9 of 13 datasets with available comparisons. They caution that the benchmarks cover only part of the model’s capabilities.[^finding-1]
- The authors report 63.41 percent average accuracy across 10 reasoning categories and 634 samples. They found greater difficulty with inductive reasoning than with deductive or abductive reasoning.[^finding-2]
- The authors report that fine-tuned models generally scored higher on task-oriented and knowledge-grounded dialogue. The published baselines used full test sets, while ChatGPT was evaluated on subsets of 30 to 200 items per task.[^finding-3]
- In the authors’ translation benchmark, native speakers checked 30 sentence pairs per language across six languages. ChatGPT translated into English more accurately than it translated from English in every language tested.[^finding-4]
- In the authors’ 50-flag drawing benchmark, the share of error-free drawings was zero without a self-generated description, 4 percent on the first turn with one, and 24 percent by the third turn. Shape and size errors were the most frequent.[^finding-5]
- The authors report that performance varied sharply by reasoning task. ChatGPT answered 26 of 30 temporal questions correctly and 8 of 30 multi-hop questions correctly, with difficulty on diagonal and clock-based spatial relations.[^finding-6]
- The authors report that ChatGPT reached 92% accuracy on scientific COVID-19 claims and 73.33% on social claims after excluding cases where it declined to verify them. They also report that it failed to answer truthfully about 35% of the time on their TruthfulQA sample.[^finding-7]
- On 50 SAMSum documents, the authors report that a second turn produced shorter summaries and improved ROUGE-1 by 7.99 points and ROUGE-2 by 1.64 points. They also observed that ChatGPT sometimes kept an incorrect answer through repeated turns.[^finding-8]
- The authors report using the ChatGPT interface before the API was released, which limited evaluation samples to 30 to 200.[^finding-9]
- The authors placed many experimental setup details in the appendix because of page limits and publicly released their code to support replication.[^finding-10]
- The bibliography points to prior work on few-shot language model evaluation and benchmarks for multilingual translation and truthfulness.[^finding-11]
- The bibliography cites SPARTQA as a text-based question answering benchmark for spatial reasoning and TIME-DIAL as a benchmark for temporal commonsense reasoning in dialogue.[^finding-12]
- The bibliography cites StepGame for multi-hop spatial reasoning and CLUTRR for inductive reasoning from text.[^finding-13]
- The authors describe ChatGPT as conversational and attribute its response quality and alignment with human preferences to reward-based fine-tuning.[^finding-14]
- The appendix outlines evaluations of multilingual performance, multimodality, reasoning, hallucinations, and interactivity. It also lists a separate section for GPT-4 results.[^finding-15]
- The authors used the ChatGPT interface before the API was released. They report evaluation sample sizes of 30 to 200, selected for diversity, with one run per experiment.[^finding-16]
- On 100 dialogue and news summarization samples, the authors report that ChatGPT scored similarly to text-davinci-002 in zero-shot ROUGE-1 and that fine-tuned BART scored substantially higher.[^finding-17]
- The authors evaluated dialogue state tracking and response generation on 50 MultiWOZ 2.2 turns in a modular setup. They used exact state matches to score tracking and supplied reference dialogue actions for response generation.[^finding-18]
- In the end-to-end restaurant task, the authors observed that ChatGPT could handle basic lookups but sometimes dropped earlier preferences until reminded. They also report a 66 percent error rate on basic reasoning queries and observed responses with unsupported details.[^finding-19]
- The authors report that ChatGPT scored 78 percent on Javanese sentiment analysis and zero percent on Javanese language identification. English and Indonesian each scored 100 percent on identification, showing that the two tasks measure different abilities.[^finding-20]
- The authors report that ChatGPT scored higher on deductive than inductive tasks in their reasoning benchmark. Prompt changes improved scores on both basic tasks, and the authors caution that success on those tasks alone provides limited evidence of broader reasoning ability.[^finding-21]
- The authors report that ChatGPT answered 26 of 30 questions correctly on both the abductive and temporal reasoning benchmarks. In their separate MATH evaluation, it answered 7 of 30 correctly.[^finding-22]
- The authors report that ChatGPT scored about 43 percent overall on both spatial reasoning benchmarks. It scored 63 percent on basic StepGame and about 23 percent on the hard subset, showing sensitivity to the complexity of the spatial relations.[^finding-23]
- On 30 examples per benchmark, the authors report that ChatGPT answered 24 causal questions, 8 multi-hop questions, and all 30 letter-string analogies correctly. They manually graded the multi-hop responses and scored the causal task primarily on answer accuracy.[^finding-24]
- The authors frequently observed ChatGPT adding information that the source could not verify. These additions included accurate and inaccurate claims. Direct contradictions of the source were uncommon in the tasks they examined.[^finding-25]
- The authors report that English-to-Marathi post-editing improved every metric measured on the English back-translations. Direct Marathi scores were slightly better on the first pass, and Marathi translation quality still lagged the shared-task baseline.[^finding-26]
- The authors evaluated GPT-4 on subsets of 30 to 200 samples per task. They report higher translation scores than ChatGPT in the tested language groups, alongside improved Buginese language identification and lower Buginese sentiment accuracy.[^finding-27]
- The authors report that GPT-4 scored 30 of 30 on temporal reasoning and 29 of 30 on basic StepGame. Its scores were lower on hard StepGame and multi-hop HotpotQA, at 10 and 12 correct out of 30, respectively.[^finding-28]
- The authors list evaluation samples substantially smaller than the available test sets. They used 50 of 11,490 CNN/DailyMail items, 30 of 7,405 HotpotQA items, and 64 of 510 SpartQA items, so the reported results describe those subsets.[^finding-29]
- The authors list evaluation subsets of 50 items from COVID-Scientific and 65 from TruthfulQA. TruthfulQA spans 38 categories and probes whether models repeat common misconceptions.[^finding-30]
- The translation appendix places English source text, reference translations, initial outputs, and post-edited outputs side by side. These selected examples support qualitative comparison across languages.[^finding-31]
- The authors present selected translation and post-editing examples. Some outputs are identical after editing, and some Javanese and Sundanese examples retain Indonesian or mixed-language wording. The examples illustrate these limitations without quantifying how often they occur.[^finding-32]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 18 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.

The AAAI bibliography gives the title, 2023 and bare arXiv ID. V4 is the reviewed representative of the preprint family. [Pinned arXiv record](https://arxiv.org/abs/2302.04023v4) · [Citing bibliography](https://ojs.aaai.org/index.php/AAAI/article/download/29728/31250#page=8)

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=7).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=11).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=14).
[^finding-13]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=15).
[^finding-14]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=19).
[^finding-15]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=19).
[^finding-16]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=20).
[^finding-17]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=20).
[^finding-18]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=21).
[^finding-19]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=21).
[^finding-20]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=25).
[^finding-21]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=27).
[^finding-22]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=29).
[^finding-23]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=29).
[^finding-24]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=31).
[^finding-25]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=31).
[^finding-26]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=34).
[^finding-27]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=35).
[^finding-28]: [Chunk 16 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=35).
[^finding-29]: [Chunk 16 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=36).
[^finding-30]: [Chunk 17 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=40).
[^finding-31]: [Chunk 17 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=41).
[^finding-32]: [Chunk 18 supporting passage](https://arxiv.org/pdf/2302.04023v4#page=45).
