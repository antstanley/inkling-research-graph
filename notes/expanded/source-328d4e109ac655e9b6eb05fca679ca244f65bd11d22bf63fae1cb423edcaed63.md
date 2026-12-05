---
type: Research Paper
title: "AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2405.14573v5
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 5673a60129459d8b8c0efbe3219ffc2ff2b311a3560e50cc488fa03eefcc35d1
reviewed_chunks: 12
extracted_characters: 111957
source_id: source-328d4e109ac655e9b6eb05fca679ca244f65bd11d22bf63fae1cb423edcaed63
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2405.14573v5#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2405.14573v5#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2405.14573v5#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2405.14573v5#page=3
  - id: finding-5
    resource: https://arxiv.org/pdf/2405.14573v5#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2405.14573v5#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2405.14573v5#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2405.14573v5#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2405.14573v5#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2405.14573v5#page=10
  - id: finding-11
    resource: https://arxiv.org/pdf/2405.14573v5#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/2405.14573v5#page=17
  - id: finding-13
    resource: https://arxiv.org/pdf/2405.14573v5#page=17
  - id: finding-14
    resource: https://arxiv.org/pdf/2405.14573v5#page=19
  - id: finding-15
    resource: https://arxiv.org/pdf/2405.14573v5#page=20
  - id: finding-16
    resource: https://arxiv.org/pdf/2405.14573v5#page=22
  - id: finding-17
    resource: https://arxiv.org/pdf/2405.14573v5#page=23
  - id: finding-18
    resource: https://arxiv.org/pdf/2405.14573v5#page=26
  - id: finding-19
    resource: https://arxiv.org/pdf/2405.14573v5#page=28
  - id: finding-20
    resource: https://arxiv.org/pdf/2405.14573v5#page=30
  - id: finding-21
    resource: https://arxiv.org/pdf/2405.14573v5#page=34

---

# Findings

- The authors introduced AndroidWorld to evaluate whether agents complete everyday mobile tasks. The benchmark runs in the Android Emulator and provides automated outcome checks for 116 tasks across 20 Android apps.[^finding-1]
- The authors report that their best agent completed 30.6% of AndroidWorld tasks and that variation in task parameters could substantially affect performance.[^finding-2]
- The authors used a configurable Android emulator to study how reliably mobile interface agents perform when task parameters and starting conditions vary.[^finding-3]
- The authors report 30.6% success for M3A on AndroidWorld and 80.0% for humans. M3A outperformed a web agent adapted to Android, while multimodal input generally yielded no improvement over text-only input.[^finding-4]
- To evaluate everyday mobile tasks reproducibly, the authors used a Pixel 6 emulator running Android 13 with fixed app versions. AndroidWorld covered 116 tasks across 20 apps and supported 92 MobileMiniWoB++ tasks.[^finding-5]
- The authors report peak agent success rates of 30.6% on AndroidWorld and 67.7% on MobileMiniWoB++. The human rates were 80.0% and 100.0%, respectively.[^finding-6]
- The authors compared M3A, M3A-Simple, and SeeAct on AndroidWorld and a 62-task MobileMiniWoB++ subset. On AndroidWorld, they report 30.6% success for M3A with GPT-4 and 19.8% for the simplified variant with the same model.[^finding-7]
- To assess robustness to task variation, the authors tested their strongest configuration under different random seeds. They report success rates of 27.6%, 26.3%, and 33.2%, with a mean of 29.0%.[^finding-8]
- The authors introduced AndroidWorld to develop and evaluate agents on Android. They report that its reproducible benchmark contains 116 tasks across 20 apps and can generate millions of distinct goals.[^finding-9]
- The authors established an M3A benchmark baseline and report that performance changes across UI layouts and device types were similar to those observed when changing random seeds.[^finding-10]
- The references cite AndroidEnv as a reinforcement learning platform for Android and Android in the Wild as a dataset for Android device control.[^finding-11]
- The authors describe AndroidWorld as supporting open-source and built-in Android apps. They observed that the open-source apps often posed harder challenges because their interfaces offered fewer shortcuts.[^finding-12]
- The benchmark represents the Android screen with screenshots and accessibility information, giving agents both a visual view and a structured description of the interface.[^finding-13]
- The authors report that their MobileMiniWoB++ implementation contains 92 tasks. They manually completed all of them in the WebView app to verify that they were solvable on a mobile interface.[^finding-14]
- To make AndroidWorld reproducible, the authors selected apps that stored data locally and could be used without a login. They sourced apps from F-Droid to control the versions used in the benchmark.[^finding-15]
- The authors used an Android emulator to evaluate human performance on AndroidWorld tasks. Two software engineers each had one attempt per task. The authors report that most errors came from misinterpreting the task or making minor mistakes.[^finding-16]
- The authors analyzed M3A benchmark failures and identified four categories involving perception, reasoning, knowledge of app interfaces, and interaction with on-screen elements.[^finding-17]
- The authors report that success rates varied across AndroidWorld benchmark seeds because different task variants changed the difficulty of the required app interactions.[^finding-18]
- The authors used human performance to set AndroidWorld step limits. They report allowing agents approximately twice as many steps as human annotators typically needed for each task.[^finding-19]
- The benchmark catalog tests everyday Android tasks such as editing notes, managing expenses, and organizing recipes. It specifies step limits and uses checks such as filesystem inspection, database queries, and exact answer matching.[^finding-20]
- The benchmark catalog covers calendar and fitness information retrieval alongside app and device tasks. Calendar answers are checked against database records, while fitness answers are checked by exact string matching.[^finding-21]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 12 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2405.14573v5 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib440) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=96).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=5).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=10).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=10).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=13).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=17).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=17).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=19).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=20).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=22).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=23).
[^finding-18]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=26).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=28).
[^finding-20]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=30).
[^finding-21]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2405.14573v5#page=34).
