---
type: Research Paper
title: "Benchmark Evaluations, Applications, and Challenges of Large Vision Language Models: A Survey"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2501.02189v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 0c3274841cbdaadd26a6794246a7524c9abf531cd033a5a066e2f23b6244440a
reviewed_chunks: 15
extracted_characters: 134584
source_id: source-0ba556df2ff9ff1f9fc0fa42877d610ac3bd0a41f6a6ad6864836aa9cf12a1fa
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2501.02189v3#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2501.02189v3#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2501.02189v3#page=6
  - id: finding-4
    resource: https://arxiv.org/pdf/2501.02189v3#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2501.02189v3#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2501.02189v3#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2501.02189v3#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/2501.02189v3#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/2501.02189v3#page=12
  - id: finding-10
    resource: https://arxiv.org/pdf/2501.02189v3#page=13
  - id: finding-11
    resource: https://arxiv.org/pdf/2501.02189v3#page=14
  - id: finding-12
    resource: https://arxiv.org/pdf/2501.02189v3#page=15
  - id: finding-13
    resource: https://arxiv.org/pdf/2501.02189v3#page=15
  - id: finding-14
    resource: https://arxiv.org/pdf/2501.02189v3#page=16
  - id: finding-15
    resource: https://arxiv.org/pdf/2501.02189v3#page=20
  - id: finding-16
    resource: https://arxiv.org/pdf/2501.02189v3#page=20
  - id: finding-17
    resource: https://arxiv.org/pdf/2501.02189v3#page=20
  - id: finding-18
    resource: https://arxiv.org/pdf/2501.02189v3#page=20
  - id: finding-19
    resource: https://arxiv.org/pdf/2501.02189v3#page=23
  - id: finding-20
    resource: https://arxiv.org/pdf/2501.02189v3#page=24
  - id: finding-21
    resource: https://arxiv.org/pdf/2501.02189v3#page=27
  - id: finding-22
    resource: https://arxiv.org/pdf/2501.02189v3#page=25
  - id: finding-23
    resource: https://arxiv.org/pdf/2501.02189v3#page=27
  - id: finding-24
    resource: https://arxiv.org/pdf/2501.02189v3#page=29
  - id: finding-25
    resource: https://arxiv.org/pdf/2501.02189v3#page=30
  - id: finding-26
    resource: https://arxiv.org/pdf/2501.02189v3#page=31
  - id: finding-27
    resource: https://arxiv.org/pdf/2501.02189v3#page=33
  - id: finding-28
    resource: https://arxiv.org/pdf/2501.02189v3#page=33
  - id: finding-29
    resource: https://arxiv.org/pdf/2501.02189v3#page=34
  - id: finding-30
    resource: https://arxiv.org/pdf/2501.02189v3#page=35

---

# Findings

- The survey reviews major vision-language models from 2019 through 2024, covering architectures, training, benchmarks, applications, and challenges such as hallucination, fairness, and safety.[^finding-1]
- The authors describe benchmarks built around multimodal questions that test whether models can interpret text in images, understand charts, or reason about video.[^finding-2]
- The authors report reviewing 38 vision-language benchmarks, including image-text and video-text datasets, and compare their evaluation metrics and data collection practices.[^finding-3]
- The authors report that most surveyed benchmarks use multiple-choice questions and argue that an emphasis on dataset size and diversity can leave evaluation quality underexamined.[^finding-4]
- Benchmark data include human-authored questions, synthetic questions with human review, and interaction records from rule-based simulators. The authors caution that caption-based questions can sometimes be answered without meaningful visual reasoning and that simulator results may transfer poorly to real settings.[^finding-5]
- Exact answer matching can reject valid paraphrases. The authors report that evaluations by language models correlate most strongly with human judgments among the approaches discussed, while scores can vary with model updates or changes in prompts.[^finding-6]
- The authors note that MMLU covers 57 distinct tasks. In the surveyed benchmarks, multiple-choice accuracy is easy to score, but models can sometimes select correct options without seeing the question, raising concerns about how well the scores measure understanding.[^finding-7]
- The survey describes accessibility applications that interpret screens and charts for users with low vision. The authors flag incorrect chart values and weak visual grounding as limitations.[^finding-8]
- The survey reviews vision-language models for robot navigation and human-robot interaction. It describes research using human demonstration videos to plan pick-and-place tasks and identifies limited adaptability in unfamiliar environments and constraints on onboard computing.[^finding-9]
- The survey describes an accessibility research environment that generates annotated simulations with agents using mobility aids. Researchers use these simulations to study occlusion and interactions.[^finding-10]
- The survey identifies hallucination as a persistent limitation in visual-language tasks. POPE evaluates whether models correctly identify which objects are present in an image using yes-or-no questions.[^finding-11]
- The CulturalVQA authors assembled 2,378 image-question pairs with multiple human-annotated answers per question. They reported better model performance on North American cultural content and worse performance on African and Islamic cultural content.[^finding-12]
- The authors aim to give practitioners an overview of vision-language model architectures, applications, and research challenges. They identify the cost of training large models and the limited supply of diverse, high-quality training data as barriers to progress.[^finding-13]
- The survey discusses unlabeled datasets, synthetic data, and interactions in simulated environments as potential sources of training data. The authors identify scaling these alternatives as an open research question.[^finding-14]
- The cited Hallu-pi study evaluates hallucination in multimodal language models using perturbed inputs. The bibliography gives the evaluation objective and setting, and leaves aggregate scores unstated.[^finding-15]
- The cited Molmo and PixMo work describes open model weights and open data for vision-language research.[^finding-16]
- The bibliography cites benchmarks for evaluating multimodal language models, including video understanding and visual question answering.[^finding-17]
- The cited work includes a vision-language model designed to detect and reason about robotic manipulation failures. The excerpt gives no experimental setting or aggregate results for that work.[^finding-18]
- The bibliography cites a dataset for real-world visual reasoning and compositional question answering. It also cites a separate dataset built from crowdsourced image annotations.[^finding-19]
- A cited robotics study uses simulation to study how robots learn everyday household tasks.[^finding-20]
- The bibliography cites a benchmark for understanding very long videos and a separate benchmark for answering questions about charts using visual and logical reasoning.[^finding-21]
- The cited research examines object hallucination in vision-language models, a limitation that can lead models to describe objects absent from an image.[^finding-22]
- The bibliography cites a simulation framework for interactive robot learning and a separate benchmark for evaluating multimodal video models.[^finding-23]
- A cited dataset is openly available at large scale and intended to train models on images and text. The excerpt gives no aggregate performance results.[^finding-24]
- The bibliography cites a Wikipedia-derived image and text dataset for multilingual multimodal learning.[^finding-25]
- The cited benchmarks include a dataset for evaluating multimodal mathematical reasoning. The entries supply no aggregate scores.[^finding-26]
- The bibliography cites a vision-language evaluation that uses changes between observations to assess hallucination.[^finding-27]
- The cited evaluations include a benchmark for multimodal understanding across disciplines. The entries provide no aggregate performance figures.[^finding-28]
- The bibliography cites a benchmark designed to evaluate long-video understanding across multiple tasks. The reference gives no aggregate results.[^finding-29]
- The bibliography cites a research web environment designed for building autonomous agents. The entry gives no details about access permissions or evaluation outcomes.[^finding-30]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 15 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The GUI-agent survey prints the title and five-author byline shared by the v1, v2 and v3 PDFs, with a bare arXiv identifier. The v4 PDF changes the title and adds Fuxiao Liu while its arXiv landing page still shows the earlier title and five authors. The review covers v3 as a representative. The exact cited revision remains unresolved. [Source evidence](https://arxiv.org/html/2411.18279v12#bib.bib57) [Source evidence](https://arxiv.org/pdf/2411.18279v12#page=86).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=6).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=10).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=10).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=12).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=13).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=14).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=15).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=15).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=16).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=20).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=20).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=20).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=20).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=23).
[^finding-20]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=24).
[^finding-21]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=27).
[^finding-22]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=25).
[^finding-23]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=27).
[^finding-24]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=29).
[^finding-25]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=30).
[^finding-26]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=31).
[^finding-27]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=33).
[^finding-28]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=33).
[^finding-29]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=34).
[^finding-30]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2501.02189v3#page=35).
