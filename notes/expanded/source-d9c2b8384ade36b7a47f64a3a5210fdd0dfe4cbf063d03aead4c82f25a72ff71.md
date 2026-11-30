---
type: Research Paper
title: "On Training Data Influence of GPT Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2404.07840v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 6b2fe9183271c1f7b6fb58b9e11123bc7471a1ff36b27ae659e6699b151c829c
reviewed_chunks: 9
extracted_characters: 77984
source_id: source-d9c2b8384ade36b7a47f64a3a5210fdd0dfe4cbf063d03aead4c82f25a72ff71
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2404.07840v3#page=3
  - id: finding-2
    resource: https://arxiv.org/pdf/2404.07840v3#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2404.07840v3#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2404.07840v3#page=3
  - id: finding-5
    resource: https://arxiv.org/pdf/2404.07840v3#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2404.07840v3#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2404.07840v3#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2404.07840v3#page=7
  - id: finding-9
    resource: https://arxiv.org/pdf/2404.07840v3#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/2404.07840v3#page=10
  - id: finding-11
    resource: https://arxiv.org/pdf/2404.07840v3#page=12
  - id: finding-12
    resource: https://arxiv.org/pdf/2404.07840v3#page=12
  - id: finding-13
    resource: https://arxiv.org/pdf/2404.07840v3#page=16
  - id: finding-14
    resource: https://arxiv.org/pdf/2404.07840v3#page=14
  - id: finding-15
    resource: https://arxiv.org/pdf/2404.07840v3#page=17
  - id: finding-16
    resource: https://arxiv.org/pdf/2404.07840v3#page=22
  - id: finding-17
    resource: https://arxiv.org/pdf/2404.07840v3#page=24
  - id: finding-18
    resource: https://arxiv.org/pdf/2404.07840v3#page=25

---

# Findings

- The authors present GPTfluence as a simulation approach for studying how training data shapes GPT performance. They benchmark it across language understanding and generation tasks using test loss, BLEU, and ROUGE.[^finding-1]
- The authors report that GPTDynamics contains more than 350 training runs spanning six model sizes and five natural language processing tasks.[^finding-2]
- The authors evaluate how well GPTfluence forecasts changes in test scores over training, using several evaluation metrics to measure performance.[^finding-3]
- For the 410 million parameter model, the authors report an average mean squared error of 0.093 for GPTfluence and 0.770 for Simfluence across five instruction tuning benchmarks.[^finding-4]
- Across the fine-tuning benchmarks, the authors report that GPTfluence reduced mean squared error by 42 percent and mean absolute error by 28 percent relative to Simfluence.[^finding-5]
- For instruction tuning on WebNLG and WMT-16, the authors report lower average prediction errors for BLEU and ROUGE-L with GPTfluence than with Simfluence at all three model sizes tested.[^finding-6]
- The authors report that GPTfluence consistently outperformed Simfluence in instruction tuning loss simulations across Pythia models ranging from 14 million to 2.8 billion parameters.[^finding-7]
- The authors report that including more training history raised final-step Spearman correlation from 0.746 to 0.785 on RTE. They observed a different pattern on WebNLG.[^finding-8]
- The authors report that GPTfluence forecasts downstream benchmark performance across GPT models ranging from 14 million to 2.8 billion parameters.[^finding-9]
- The authors report more than 352 training experiments across six model sizes. Their evaluation used a subset of FLAN, leaving broader task and language coverage for future research.[^finding-10]
- The authors evaluate training-data attribution on a FLAN subset spanning natural language understanding and generation, including inference, sentiment classification, reading comprehension, structured data to text, and translation.[^finding-11]
- The authors report averaging benchmark results over five held-out runs. They use BLEU and ROUGE-L alongside test loss for WebNLG and WMT16 German-to-English translation.[^finding-12]
- For RTE fine-tuning, the authors report a final-step rank correlation of 0.913 when only training data were unseen and a correlation near zero when test data were unseen.[^finding-13]
- The authors report inference latencies of 0.2 seconds per sample for GPTfluence, 0.1 for Simfluence, and 153 for TracIn-CP in their computational benchmark.[^finding-14]
- The authors plot measured test loss and forecasts from GPTfluence and other attribution methods during instruction tuning of Pythia-410M and Pythia-1B across five benchmark datasets.[^finding-15]
- For Pythia-410M fine-tuning on WebNLG and WMT16 German-to-English translation, the authors compare GPTfluence and Simfluence forecasts with measured BLEU and ROUGE-L scores over training.[^finding-16]
- In their training-data attribution research on the WebNLG benchmark, the authors compare GPTfluence’s simulated loss with measured loss across training steps when both the training and test data are unseen.[^finding-17]
- The authors use BLEU and ROUGE-L as benchmark metrics and plot simulated and measured scores across training steps under different conditions involving unseen data.[^finding-18]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2404.07840v3 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2405.00208v3#bib.bib236) [Citing source 2](https://arxiv.org/pdf/2405.00208v3#page=45).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=3).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=7).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=10).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=12).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=12).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=16).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=14).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=17).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=22).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=24).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2404.07840v3#page=25).
