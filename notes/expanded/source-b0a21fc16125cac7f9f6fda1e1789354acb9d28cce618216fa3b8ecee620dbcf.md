---
type: Research Paper
title: "Latent State Estimation Helps UI Agents to Reason"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2405.11120v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: cd818c50422c28842c07f74e3e50039d91002801e90efc04db620ca8ac7d38f2
reviewed_chunks: 10
extracted_characters: 90718
source_id: source-b0a21fc16125cac7f9f6fda1e1789354acb9d28cce618216fa3b8ecee620dbcf
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2405.11120v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2405.11120v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2405.11120v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2405.11120v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2405.11120v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2405.11120v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2405.11120v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2405.11120v1#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/2405.11120v1#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/2405.11120v1#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/2405.11120v1#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/2405.11120v1#page=16
  - id: finding-13
    resource: https://arxiv.org/pdf/2405.11120v1#page=17
  - id: finding-14
    resource: https://arxiv.org/pdf/2405.11120v1#page=20
  - id: finding-15
    resource: https://arxiv.org/pdf/2405.11120v1#page=21
  - id: finding-16
    resource: https://arxiv.org/pdf/2405.11120v1#page=21
  - id: finding-17
    resource: https://arxiv.org/pdf/2405.11120v1#page=28
  - id: finding-18
    resource: https://arxiv.org/pdf/2405.11120v1#page=28
  - id: finding-19
    resource: https://arxiv.org/pdf/2405.11120v1#page=30
  - id: finding-20
    resource: https://arxiv.org/pdf/2405.11120v1#page=30

---

# Findings

- The authors studied whether language models could infer what happened in an app and how far a task had progressed when screen descriptions were incomplete and actions could have unexpected results.[^finding-1]
- The authors evaluated 135 tasks across 48 apps and websites. They report more than 76% accuracy at inferring aspects of task state and up to 1.6 times as many completed tasks when agents used those estimates.[^finding-2]
- The design uses plain-language estimates to describe what is on screen, what happened, and whether the task is complete. Screen descriptions can omit useful labels, include hidden content, or leave it unclear which elements are interactive.[^finding-3]
- The authors used three live Android benchmarks on emulated devices to assess whether agents could complete goals expressed in everyday language as mistakes accumulated over a task.[^finding-4]
- The authors report accuracy of 76.8% to 97.3% across five types of estimates on 40 sampled tasks. When mistakes actually occurred, the model correctly detected and described them 25.9% of the time.[^finding-5]
- The authors say annotators signed a data use agreement and provided no personal data. A separate comparison with human volunteers covered five tasks and 27 steps, limiting the scope of that comparison.[^finding-6]
- The authors report that pooled task success rose across all three methods, with the largest gain from 28.1% to 45.9%. Requiring the agent to stop immediately after completing the task lowered the best success rate to 41.5%.[^finding-7]
- The authors evaluated one platform, one language model, and one way of representing screens. They note that mistakes can accumulate over multiple steps, which helps explain why high accuracy on individual steps yielded modest end-to-end success.[^finding-8]
- The authors report improvements across all tested reasoning methods when they incorporated estimates of the underlying task state. Cost limited the evaluation to a fixed set of methods.[^finding-9]
- The authors identify broader access to mobile applications as a potential benefit for users with visual impairments.[^finding-10]
- The authors report that concise screen descriptions performed as well as or better than direct conversions of accessibility data while using fewer tokens. Accessibility data could omit important elements or lag behind the screen.[^finding-11]
- The benchmark used everyday Android tasks written by compensated annotators who were informed of the intended use. The collected data underwent legal and privacy review.[^finding-12]
- The study used simplified mobile screen descriptions that highlighted relevant interface elements. Those descriptions could differ from the actual visual layout.[^finding-13]
- The authors report improved accuracy in recognizing when a mobile task was complete. The design aimed to avoid unnecessary steps after the user’s goal was reached.[^finding-14]
- The authors made minimal changes between the paired zero-shot test conditions to compare performance with and without estimates of the underlying task state.[^finding-15]
- The authors designed the task-state condition to use a dedicated completion estimate so the assistant could stop once the user’s goal was achieved.[^finding-16]
- The authors present ten sample goals from each Android benchmark. The goals cover everyday activities such as adjusting settings, browsing, and managing reminders.[^finding-17]
- Annotators familiar with Android reviewed screenshots and action visualizations to assess whether agents accurately described the screen and understood what had just happened.[^finding-18]
- The authors assessed task completion, partial progress, and whether agents stopped at the right time as separate outcomes.[^finding-19]
- The authors report that an always-incomplete baseline achieved 92.8% overall accuracy and that their agent recognized 81.0% of genuinely completed cases. Completed cases were rare, limiting what overall accuracy could show.[^finding-20]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 10 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2405.11120v1. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib325) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=93).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=13).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=16).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=17).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=20).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=21).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=21).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=28).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=28).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=30).
[^finding-20]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2405.11120v1#page=30).
