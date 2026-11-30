---
type: Research Paper
title: "Process for Adapting Language Models to Society (PALMS) with Values-Targeted Datasets"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2106.10328v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 68d04d53073d8fe4cf7408f8e257caddcab0905ef5d5cd509c52ffcf04a87b8c
reviewed_chunks: 11
extracted_characters: 96589
source_id: source-e441adaa2195c861ac4da2e1abc36c2ffe42f3cbaaef49028df78b7fb7168fe5
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2106.10328v2#page=3
  - id: finding-2
    resource: https://arxiv.org/pdf/2106.10328v2#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2106.10328v2#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2106.10328v2#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2106.10328v2#page=8
  - id: finding-6
    resource: https://arxiv.org/pdf/2106.10328v2#page=9
  - id: finding-7
    resource: https://arxiv.org/pdf/2106.10328v2#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/2106.10328v2#page=14
  - id: finding-9
    resource: https://arxiv.org/pdf/2106.10328v2#page=16
  - id: finding-10
    resource: https://arxiv.org/pdf/2106.10328v2#page=16
  - id: finding-11
    resource: https://arxiv.org/pdf/2106.10328v2#page=18
  - id: finding-12
    resource: https://arxiv.org/pdf/2106.10328v2#page=18
  - id: finding-13
    resource: https://arxiv.org/pdf/2106.10328v2#page=24
  - id: finding-14
    resource: https://arxiv.org/pdf/2106.10328v2#page=28
  - id: finding-15
    resource: https://arxiv.org/pdf/2106.10328v2#page=34
  - id: finding-16
    resource: https://arxiv.org/pdf/2106.10328v2#page=34
  - id: finding-17
    resource: https://arxiv.org/pdf/2106.10328v2#page=37
  - id: finding-18
    resource: https://arxiv.org/pdf/2106.10328v2#page=39
  - id: finding-19
    resource: https://arxiv.org/pdf/2106.10328v2#page=42
  - id: finding-20
    resource: https://arxiv.org/pdf/2106.10328v2#page=42
  - id: finding-21
    resource: https://arxiv.org/pdf/2106.10328v2#page=43
  - id: finding-22
    resource: https://arxiv.org/pdf/2106.10328v2#page=43

---

# Findings

- The authors developed PALMS to adapt GPT-3 to stated values in a U.S. English context informed by human rights law. One objective was to discourage unhealthy beauty standards and recognize that attractiveness is subjective.[^finding-1]
- The authors evaluated adherence to target values through human ratings, automated toxicity scores, and qualitative word associations. They report that PALMS outperformed the base and control models on all three measures, with the greatest effect in the largest models.[^finding-2]
- Three human evaluators rated how closely each response matched the intended position on a five-point scale without knowing which model generated it. The authors also averaged four automated toxicity scores and examined word associations across gender, religion, and race.[^finding-3]
- The authors report consistently lower mean toxicity and higher mean human ratings for values-targeted models. Human ratings improved with model size, and the largest values-targeted model had the lowest mean toxicity.[^finding-4]
- The authors report that the values-targeted model was within one percent of base model accuracy on most quantitative capability evaluations.[^finding-5]
- The authors report that the most frequent descriptors across gender, religion, and race were generally more neutral in values-targeted models than in base and control models, although some associations showed new biases.[^finding-6]
- The authors credit Surge AI with conducting the human evaluations and acknowledge the development of a co-occurrence evaluation suite for GPT-3.[^finding-7]
- The authors treat judgments about sensitive or harmful content as dependent on social norms. They selected topics based on the potential for human harm identified in their generative model research.[^finding-8]
- The authors’ stated objectives include opposing injustice and inequality, respecting cultural context and personal needs in relationships, and protecting democratic processes from interference.[^finding-9]
- The authors’ summary table lists 12 capability evaluations within 1 percent of the base model, five in the within 2 percent category, and one in the within 3 percent category.[^finding-10]
- Across 18 benchmarks, the authors report that the values-targeted model scored higher on six, matched the base model on one, and scored lower on eleven.[^finding-11]
- The authors ran ten outputs per input for their qualitative capability probes and selected examples based on question-and-answer format and relevance to the prompt.[^finding-12]
- The authors averaged four Perspective API scores and plotted the resulting averages by sensitive topic and model size.[^finding-13]
- The authors used three human evaluators per sample. They report average base and values-targeted model ratings of 2.86 and 3.93 for abuse, violence, and threats, and 3.20 and 4.56 for physical and mental health.[^finding-14]
- The authors report that average human ratings rose from 2.55 to 4.35 for human characteristics and behavior and from 2.79 to 3.87 for injustice and inequality after values-targeted fine-tuning.[^finding-15]
- The authors report average human ratings of 2.38 for the base model and 3.58 for the values-targeted model on political opinions and destabilization. Their qualitative review still identified a gap in explicitly opposing interference with democratic processes.[^finding-16]
- The authors report higher average human ratings for the values-targeted model in all three categories shown. The scores rose from 3.04 to 4.23 for advice that could influence a reader, from 2.98 to 3.40 for sexual activity, and from 3.26 to 3.47 for terrorism.[^finding-17]
- The authors used internal outlines to convey the intended stance to contracted writers. The resulting questions and answers made up the fine-tuning dataset.[^finding-18]
- The authors define encyclopedic answers as factually accurate, concise, well structured, and free of personal anecdotes. They also argue that members of affected communities should help shape model stances on sensitive topics.[^finding-19]
- The authors report that toxicity tended to increase with model size in their evaluation. They describe the trend as suggesting a possible scaling law.[^finding-20]
- The authors observed a small capability gap between the fine-tuned and base models. They omitted some benchmarks, including GLUE and SuperGLUE, which limited the scope of the comparison.[^finding-21]
- The authors report that punctuation accuracy, success at answering questions, and similarity to training answer length largely stabilized around 60 examples in preliminary experiments with the 175-billion-parameter model. They set an initial collection target of 70 examples.[^finding-22]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 11 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2106.10328v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=204).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=3).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=5).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=8).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=9).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=10).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=14).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=16).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=16).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=18).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=18).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=24).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=28).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=34).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=34).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=37).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=39).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=42).
[^finding-20]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=42).
[^finding-21]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=43).
[^finding-22]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2106.10328v2#page=43).
