---
type: Research Paper
title: "Continual Learning of Large Language Models: A Comprehensive Survey"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2404.16789v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 6fa4928c21ea298d23c521643ea1fe56541500391b80b8558422e4832da06aa6
reviewed_chunks: 26
extracted_characters: 237890
source_id: source-f0d9c79495203293f97fef2ecfafa8e9ec9dfc65d34de27dbd1a9b5a9ea5f1b2
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2404.16789v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2404.16789v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2404.16789v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2404.16789v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2404.16789v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2404.16789v1#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2404.16789v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2404.16789v1#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/2404.16789v1#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2404.16789v1#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/2404.16789v1#page=12
  - id: finding-12
    resource: https://arxiv.org/pdf/2404.16789v1#page=13
  - id: finding-13
    resource: https://arxiv.org/pdf/2404.16789v1#page=14
  - id: finding-14
    resource: https://arxiv.org/pdf/2404.16789v1#page=15
  - id: finding-15
    resource: https://arxiv.org/pdf/2404.16789v1#page=17
  - id: finding-16
    resource: https://arxiv.org/pdf/2404.16789v1#page=17
  - id: finding-17
    resource: https://arxiv.org/pdf/2404.16789v1#page=18
  - id: finding-18
    resource: https://arxiv.org/pdf/2404.16789v1#page=19
  - id: finding-19
    resource: https://arxiv.org/pdf/2404.16789v1#page=20
  - id: finding-20
    resource: https://arxiv.org/pdf/2404.16789v1#page=21
  - id: finding-21
    resource: https://arxiv.org/pdf/2404.16789v1#page=23
  - id: finding-22
    resource: https://arxiv.org/pdf/2404.16789v1#page=23
  - id: finding-23
    resource: https://arxiv.org/pdf/2404.16789v1#page=24
  - id: finding-24
    resource: https://arxiv.org/pdf/2404.16789v1#page=25
  - id: finding-25
    resource: https://arxiv.org/pdf/2404.16789v1#page=26
  - id: finding-26
    resource: https://arxiv.org/pdf/2404.16789v1#page=27
  - id: finding-27
    resource: https://arxiv.org/pdf/2404.16789v1#page=28
  - id: finding-28
    resource: https://arxiv.org/pdf/2404.16789v1#page=29
  - id: finding-29
    resource: https://arxiv.org/pdf/2404.16789v1#page=30
  - id: finding-30
    resource: https://arxiv.org/pdf/2404.16789v1#page=30
  - id: finding-31
    resource: https://arxiv.org/pdf/2404.16789v1#page=32
  - id: finding-32
    resource: https://arxiv.org/pdf/2404.16789v1#page=34
  - id: finding-33
    resource: https://arxiv.org/pdf/2404.16789v1#page=34
  - id: finding-34
    resource: https://arxiv.org/pdf/2404.16789v1#page=34
  - id: finding-35
    resource: https://arxiv.org/pdf/2404.16789v1#page=37
  - id: finding-36
    resource: https://arxiv.org/pdf/2404.16789v1#page=38
  - id: finding-37
    resource: https://arxiv.org/pdf/2404.16789v1#page=39
  - id: finding-38
    resource: https://arxiv.org/pdf/2404.16789v1#page=41
  - id: finding-39
    resource: https://arxiv.org/pdf/2404.16789v1#page=42
  - id: finding-40
    resource: https://arxiv.org/pdf/2404.16789v1#page=42
  - id: finding-41
    resource: https://arxiv.org/pdf/2404.16789v1#page=45
  - id: finding-42
    resource: https://arxiv.org/pdf/2404.16789v1#page=46
  - id: finding-43
    resource: https://arxiv.org/pdf/2404.16789v1#page=47
  - id: finding-44
    resource: https://arxiv.org/pdf/2404.16789v1#page=48
  - id: finding-45
    resource: https://arxiv.org/pdf/2404.16789v1#page=49
  - id: finding-46
    resource: https://arxiv.org/pdf/2404.16789v1#page=51
  - id: finding-47
    resource: https://arxiv.org/pdf/2404.16789v1#page=52
  - id: finding-48
    resource: https://arxiv.org/pdf/2404.16789v1#page=54
  - id: finding-49
    resource: https://arxiv.org/pdf/2404.16789v1#page=55
  - id: finding-50
    resource: https://arxiv.org/pdf/2404.16789v1#page=56
  - id: finding-51
    resource: https://arxiv.org/pdf/2404.16789v1#page=57
  - id: finding-52
    resource: https://arxiv.org/pdf/2404.16789v1#page=57

---

# Findings

- The survey identifies catastrophic forgetting as a central challenge in adapting large language models while preserving their performance on earlier tasks.[^finding-1]
- The authors call for practical, accessible benchmarks and methods that reduce forgetting and support knowledge transfer.[^finding-2]
- The authors describe model refinement as correcting selected outputs while preserving the model’s responses to other inputs.[^finding-3]
- The authors describe continual learning as adapting to successive tasks while retaining earlier capabilities when access to prior observations is limited or unavailable.[^finding-4]
- The survey distinguishes three continual learning settings. In the class-incremental formulation presented here, the model must infer both the label and the task identity.[^finding-5]
- The authors describe replay as retaining a small set of earlier examples so that training on new data can still account for past tasks.[^finding-6]
- The authors describe vertical continual learning as adapting a general-purpose model to more specific domains and tasks while preserving its general knowledge.[^finding-7]
- The authors describe horizontal continual learning as updating models as new data arrives and define horizontal forgetting as a decline in performance on earlier tasks.[^finding-8]
- The survey identifies long task sequences and abrupt shifts in task distributions as challenges that can increase forgetting during continual learning.[^finding-9]
- The survey authors report that the longest sequence in the continual pre-training studies they reviewed covered eight domains, leaving performance over longer sequences uncertain.[^finding-10]
- The authors of a sequential language learning study report that prior training helped models acquire new languages across the tested orders, while the degree of forgetting depended on language order.[^finding-11]
- The survey describes temporal adaptation as balancing three goals for language models. Models must retain existing knowledge, acquire new knowledge, and revise facts that have become outdated.[^finding-12]
- The survey authors describe how unlabeled domain-specific data helps adapt general-purpose language models to downstream tasks.[^finding-13]
- The survey authors report that 22 of 33 papers evaluated forgetting or used continual learning techniques to preserve general knowledge.[^finding-14]
- The SaulLM authors report drawing legal texts from multiple jurisdictions and using 94 billion tokens for legal-domain pre-training after combining their corpus with existing datasets.[^finding-15]
- The authors of a Chinese medical language model study report that both models improved on a medical examination evaluation while their performance on general-domain datasets declined as training progressed.[^finding-16]
- The study authors report that models pretrained on just 10 percent of the collected data outperformed models trained on the full dataset, with no observed loss of open-domain capabilities.[^finding-17]
- OceanGPT uses a corpus of ocean science literature that emphasizes recent research and historically significant works.[^finding-18]
- Code Llama mixes natural language with code during continued pretraining to help preserve its ability to understand natural language.[^finding-19]
- The AdaptLLM authors report that turning domain texts into reading and question-answering tasks improved domain adaptation compared with training on raw texts and resulted in minimal forgetting.[^finding-20]
- The survey authors report that all 34 papers in their table explicitly use continual learning techniques. Their estimates of how many papers introduce new techniques differ between the table caption and the main text.[^finding-21]
- A model can retain distinct representations for earlier tasks and still forget details needed to perform those tasks.[^finding-22]
- The CT0 authors report that their model learned eight new tasks while maintaining strong performance on previously learned tasks.[^finding-23]
- Model refinement aims to correct specific errors while preserving performance on other inputs. Continual model refinement applies this goal to a stream of successive updates.[^finding-24]
- The authors describe continual model alignment as adapting to evolving human values and data while preserving capabilities that alignment can erode.[^finding-25]
- The authors report that fine-tuning multimodal models can degrade performance on tasks from pre-training and on tasks learned during earlier rounds of fine-tuning.[^finding-26]
- The authors cite experiments in which replay and model expansion worked across several multimodal fine-tuning settings, while regularization worked well only after joint instruction tuning on multiple tasks.[^finding-27]
- The authors distinguish overall performance, forgetting on previously learned tasks, and forward transfer to tasks the model has yet to train on.[^finding-28]
- The authors explain that the reference preference model score measures how closely a model's outputs match the human preferences captured by a reference model.[^finding-29]
- The authors identify a gap in widely recognized benchmarks for continual pre-training under temporal shifts. They describe TemporalWiki as supporting incremental learning research through differences between neighboring Wikipedia snapshots.[^finding-30]
- The authors describe CoIN as a multimodal benchmark spanning eight task categories that assesses instruction following and retention of general knowledge.[^finding-31]
- The authors argue that when past training data remain accessible, computational efficiency can become the main constraint. Access to past data remains a concern when model suppliers withhold training data or privacy rules prevent retention.[^finding-32]
- The authors identify a research gap in theoretical guarantees for continual learning in large language models and in explanations of how these models forget.[^finding-33]
- The authors discuss controllable model memory in the context of users withdrawing consent for the use of their data.[^finding-34]
- The bibliography cites FairLex, a multilingual benchmark for evaluating fairness in legal text processing.[^finding-35]
- The bibliography cites a reading comprehension dataset whose questions require readers to identify which expressions refer to the same entity.[^finding-36]
- Dua and colleagues introduced DROP, a reading comprehension benchmark that requires discrete reasoning across paragraphs.[^finding-37]
- Hartvigsen and colleagues investigated lifelong model editing using discrete key-value adaptors.[^finding-38]
- Hu and colleagues introduced MeetingBank as a benchmark for evaluating meeting summarization.[^finding-39]
- Jeblick and colleagues conducted an exploratory case study on using ChatGPT to simplify radiology reports.[^finding-40]
- Lin introduced ROUGE as a software package for automatically evaluating summaries.[^finding-41]
- Loureiro and colleagues presented TimeLMs, a set of language models based on Twitter data that account for changes in language over time.[^finding-42]
- Mishra and colleagues presented OCR-VQA, a visual question answering task that involves reading text in images.[^finding-43]
- Nguyen and colleagues presented AstroLLaMA as a foundation model specialized for astronomy.[^finding-44]
- Raffel and colleagues investigate the limits of transfer learning with a unified text-to-text transformer.[^finding-45]
- Soldaini and colleagues describe Dolma as an open corpus of three trillion tokens for language model pretraining research.[^finding-46]
- Van de Ven, Tuytelaars, and Tolias distinguish three types of incremental learning.[^finding-47]
- Wu and colleagues introduce BloombergGPT as a large language model for finance.[^finding-48]
- Yang, Pan, and Gan report an association between stably maintained dendritic spines and lifelong memories.[^finding-49]
- Zhai and colleagues investigate catastrophic forgetting in multimodal large language models.[^finding-50]
- Zhou and colleagues study temporal commonsense understanding by examining how people compare the durations of everyday activities.[^finding-51]
- Zhu and colleagues present Model Tailor as an approach to mitigating catastrophic forgetting in multimodal large language models.[^finding-52]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 26 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.

The NeurIPS bibliography prints seven authors, matching the April 2024 arXiv v1. V2 and v3 list two additional authors, Zifeng Wang and Sayna Ebrahimi. [Pinned arXiv record](https://arxiv.org/abs/2404.16789v1) · [Citing bibliography](https://proceedings.neurips.cc/paper_files/paper/2024/file/1cc8db5884a7474b4771762b6f0c8ee1-Paper-Datasets_and_Benchmarks_Track.pdf#page=20)

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=10).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=10).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=12).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=12).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=13).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=14).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=15).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=17).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=17).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=18).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=19).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=20).
[^finding-20]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=21).
[^finding-21]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=23).
[^finding-22]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=23).
[^finding-23]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=24).
[^finding-24]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=25).
[^finding-25]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=26).
[^finding-26]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=27).
[^finding-27]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=28).
[^finding-28]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=29).
[^finding-29]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=30).
[^finding-30]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=30).
[^finding-31]: [Chunk 16 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=32).
[^finding-32]: [Chunk 16 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=34).
[^finding-33]: [Chunk 17 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=34).
[^finding-34]: [Chunk 17 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=34).
[^finding-35]: [Chunk 18 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=37).
[^finding-36]: [Chunk 18 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=38).
[^finding-37]: [Chunk 19 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=39).
[^finding-38]: [Chunk 19 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=41).
[^finding-39]: [Chunk 20 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=42).
[^finding-40]: [Chunk 20 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=42).
[^finding-41]: [Chunk 21 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=45).
[^finding-42]: [Chunk 21 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=46).
[^finding-43]: [Chunk 22 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=47).
[^finding-44]: [Chunk 22 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=48).
[^finding-45]: [Chunk 23 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=49).
[^finding-46]: [Chunk 23 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=51).
[^finding-47]: [Chunk 24 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=52).
[^finding-48]: [Chunk 24 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=54).
[^finding-49]: [Chunk 25 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=55).
[^finding-50]: [Chunk 25 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=56).
[^finding-51]: [Chunk 26 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=57).
[^finding-52]: [Chunk 26 supporting passage](https://arxiv.org/pdf/2404.16789v1#page=57).
