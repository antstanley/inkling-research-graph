---
type: Research Paper
title: "A Dataset for Interactive Vision-Language Navigation with Unknown Command Feasibility"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2202.02312v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: a8788af4bcb8715654298db1047432d40703597dc51f267b75808ed80e38c37f
reviewed_chunks: 8
extracted_characters: 75277
source_id: source-1ea84beed5fda2932538f35cabbba781aee771de1df394e9f18afe8c7f07fbf7
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2202.02312v3#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2202.02312v3#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2202.02312v3#page=6
  - id: finding-4
    resource: https://arxiv.org/pdf/2202.02312v3#page=7
  - id: finding-5
    resource: https://arxiv.org/pdf/2202.02312v3#page=9
  - id: finding-6
    resource: https://arxiv.org/pdf/2202.02312v3#page=9
  - id: finding-7
    resource: https://arxiv.org/pdf/2202.02312v3#page=12
  - id: finding-8
    resource: https://arxiv.org/pdf/2202.02312v3#page=12
  - id: finding-9
    resource: https://arxiv.org/pdf/2202.02312v3#page=17
  - id: finding-10
    resource: https://arxiv.org/pdf/2202.02312v3#page=18
  - id: finding-11
    resource: https://arxiv.org/pdf/2202.02312v3#page=19
  - id: finding-12
    resource: https://arxiv.org/pdf/2202.02312v3#page=26
  - id: finding-13
    resource: https://arxiv.org/pdf/2202.02312v3#page=32
  - id: finding-14
    resource: https://arxiv.org/pdf/2202.02312v3#page=33
  - id: finding-15
    resource: https://arxiv.org/pdf/2202.02312v3#page=36

---

# Findings

- The authors introduced MoTIF to study whether natural language commands can be completed in mobile apps when their feasibility is unknown. The dataset records reasons for infeasibility and includes follow-up questions for research on resolving ambiguity.[^finding-1]
- The authors report 6,100 natural language commands across 125 app environments and a median of eight screens visited per action sequence.[^finding-2]
- MoTIF annotators used a study interface connected to physical Android phones and received anonymized credentials. The authors held out 10% of demonstrations for feasibility testing and included only app and task pairs with unanimous feasibility labels.[^finding-3]
- The authors report 4,707 task demonstrations and 646 follow-up questions. They report that at least five crowd workers deemed 29.2% of the resulting tasks infeasible.[^finding-4]
- The authors report that their best feasibility classifier achieved an average F1 score of 61.1 over ten runs using the command, app view hierarchy, and screen image. They treated infeasibility as the positive class.[^finding-5]
- The authors report that the classifier labeled about 44% of infeasible tasks as feasible and about 5% of feasible tasks as infeasible.[^finding-6]
- The authors evaluated task automation on separate MoTIF splits for apps seen and unseen during training. Navigation models were tested in offline versions of the Android apps that approximated the available states and actions.[^finding-7]
- The authors report that Seq2Act led all evaluated metrics, with complete sequence accuracy for joint action prediction and grounding of 32.4% on seen apps and 28.3% on unseen apps.[^finding-8]
- The references situate the study of vision and language navigation under uncertain command feasibility alongside prior work on grounded instructions, mobile interfaces, and accessibility.[^finding-9]
- The authors built the English language MoTIF dataset to study which Android app tasks users request and whether those tasks are feasible. They report hiring 34 annotators and selecting apps from 15 categories.[^finding-10]
- The study collected human task demonstrations on a physical Android device through a research website. The authors provided anonymized login information to avoid collecting personally identifying information.[^finding-11]
- The authors report that nearly all MoTIF tasks contained fewer than ten words and that 296 app and task pairs fell in the 90 to 100 percent feasibility agreement range.[^finding-12]
- On MoTIF, the authors report a best task feasibility F1 score of 61.1 using screen and interface features, compared with 20.1 for the random baseline.[^finding-13]
- The authors tested mobile task automation in offline Android app environments reconstructed from MoTIF demonstrations. They report that adding RicoSCA training data raised Seq2Seq complete sequence accuracy for joint action and grounding from 15.9 to 22.5 percent on seen apps and from 11.7 to 17.7 percent on unseen apps.[^finding-14]
- In the task generalization tests, the authors report that both Seq2Seq and MOCA scored higher when they had seen the app during training and encountered the task in other apps than when they had seen the task but were tested on an unseen app.[^finding-15]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 8 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2202.02312v3 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2411.18279v12#bib.bib356) [Citing source 2](https://arxiv.org/pdf/2411.18279v12#page=93).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=6).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=7).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=9).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=9).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=12).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=12).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=17).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=18).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=19).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=26).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=32).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=33).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2202.02312v3#page=36).
