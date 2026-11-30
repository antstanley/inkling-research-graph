---
type: Research Paper
title: "Symbiotic Cooperation for Web Agents: Harnessing Complementary Strengths of Large and Small LLMs"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2502.07942v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: d6497ce7b052dc7659320efccf97ceb0a56d38267b38a986abb24d7f44ac5735
reviewed_chunks: 13
extracted_characters: 122453
source_id: source-3ed7653527db61bb0ae75f2a66c2d7ce74b9be405cda5e7faba7ba2adfcc44dc
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2502.07942v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2502.07942v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2502.07942v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2502.07942v2#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2502.07942v2#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2502.07942v2#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2502.07942v2#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/2502.07942v2#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/2502.07942v2#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2502.07942v2#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/2502.07942v2#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/2502.07942v2#page=16
  - id: finding-13
    resource: https://arxiv.org/pdf/2502.07942v2#page=16
  - id: finding-14
    resource: https://arxiv.org/pdf/2502.07942v2#page=17
  - id: finding-15
    resource: https://arxiv.org/pdf/2502.07942v2#page=21
  - id: finding-16
    resource: https://arxiv.org/pdf/2502.07942v2#page=23
  - id: finding-17
    resource: https://arxiv.org/pdf/2502.07942v2#page=27
  - id: finding-18
    resource: https://arxiv.org/pdf/2502.07942v2#page=32
  - id: finding-19
    resource: https://arxiv.org/pdf/2502.07942v2#page=36
  - id: finding-20
    resource: https://arxiv.org/pdf/2502.07942v2#page=44
  - id: finding-21
    resource: https://arxiv.org/pdf/2502.07942v2#page=44

---

# Findings

- The authors report that AgentSymbiotic reached 52% success with a large model and 49% with a distilled 8B model on WebArena.[^finding-1]
- AgentSymbiotic pairs large and small language models in an iterative training framework. The authors propose using the different choices made by smaller models to diversify the training data.[^finding-2]
- The authors argue that smaller models can explore a broader range of possibilities within a fixed budget, while larger models are better at choosing actions in familiar situations.[^finding-3]
- The authors define synergy as the gain in task success from iterative cooperation over the better of the two models working alone.[^finding-4]
- Across 812 simulated WebArena tasks, the authors report success rates of 52.1% for AgentSymbiotic with Claude 3.5, 48.5% with LLaMA 8B, and 50.5% for the hybrid configuration.[^finding-5]
- The authors propose a privacy mode that uses a locally deployed small model for steps flagged as sensitive and a cloud model for other steps.[^finding-6]
- In the WebArena ablation study, the authors report that LLaMA 8B reached 40.8% success with supervised fine-tuning, 46.8% with speculative data synthesis, and 48.5% when speculative synthesis and multi-task learning were combined.[^finding-7]
- The authors report that their detector classified 61.2% of benchmark cases as privacy-related. WebArena lacked privacy labels, so the authors could not quantify how well the hybrid mode protected privacy.[^finding-8]
- The authors say they designed their experiments for transparency and prioritized reproducibility, explainability, and the principle of doing no harm.[^finding-9]
- The references include research on teaching small language models to reason and a survey of knowledge distillation for large language models.[^finding-10]
- The references include OSWorld, a benchmark for evaluating multimodal agents on open-ended computer tasks.[^finding-11]
- WebArena evaluates whether language models can navigate websites, retrieve information, and complete tasks in simulated online environments.[^finding-12]
- Chen and colleagues reported a 77 percent increase in HotpotQA performance after fine-tuning a smaller model on 500 teacher-generated agent trajectories.[^finding-13]
- The authors compared AgentSymbiotic with several baseline approaches for web-agent evaluation using the WebArena benchmark environment.[^finding-14]
- The authors describe distilling a larger teacher model into a smaller student model with training objectives for action prediction and reasoning.[^finding-15]
- The authors describe a privacy classifier that checks browser observations and prompts for sensitive personal information.[^finding-16]
- The authors describe an adaptive reasoning framework that varies the depth of analysis with query complexity, stakes, time sensitivity, and available information.[^finding-17]
- The authors describe a web agent evaluation that assesses whether prior examples help predict the next action given the task, interaction history, and current observation.[^finding-18]
- In the filtering example, the authors report that only the prior example matching the current objective was judged useful for predicting the next action.[^finding-19]
- The authors identify a risk that errors made by a small language model could compound across iterative updates and introduce unintended bias.[^finding-20]
- The authors flag imperfect detection as a privacy risk and warn that synthesized knowledge may contain hallucinations or misleading information.[^finding-21]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 13 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2502.07942v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib289) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=92).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=7).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=10).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=12).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=13).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=16).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=16).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=17).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=21).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=23).
[^finding-17]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=27).
[^finding-18]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=32).
[^finding-19]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=36).
[^finding-20]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=44).
[^finding-21]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2502.07942v2#page=44).
