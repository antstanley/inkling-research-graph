---
type: Research Paper
title: "Language Models are General-Purpose Interfaces"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2206.06336v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices."
source_sha256: 4b3373b2316b9c8ddcdc9d5b533100e4b1b0dcaad3629c67851c3ba37d23a024
reviewed_chunks: 11
extracted_characters: 102386
source_id: source-379ce0a351f77b3cb93eecd590b71068e8aeb216ac1cc39dcfeeebf1ff450556
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2206.06336v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2206.06336v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2206.06336v1#page=6
  - id: finding-4
    resource: https://arxiv.org/pdf/2206.06336v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2206.06336v1#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2206.06336v1#page=9
  - id: finding-7
    resource: https://arxiv.org/pdf/2206.06336v1#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/2206.06336v1#page=11
  - id: finding-9
    resource: https://arxiv.org/pdf/2206.06336v1#page=13
  - id: finding-10
    resource: https://arxiv.org/pdf/2206.06336v1#page=16
  - id: finding-11
    resource: https://arxiv.org/pdf/2206.06336v1#page=16
  - id: finding-12
    resource: https://arxiv.org/pdf/2206.06336v1#page=17
  - id: finding-13
    resource: https://arxiv.org/pdf/2206.06336v1#page=19
  - id: finding-14
    resource: https://arxiv.org/pdf/2206.06336v1#page=20
  - id: finding-15
    resource: https://arxiv.org/pdf/2206.06336v1#page=21
  - id: finding-16
    resource: https://arxiv.org/pdf/2206.06336v1#page=21
  - id: finding-17
    resource: https://arxiv.org/pdf/2206.06336v1#page=24
  - id: finding-18
    resource: https://arxiv.org/pdf/2206.06336v1#page=25
  - id: finding-19
    resource: https://arxiv.org/pdf/2206.06336v1#page=27
  - id: finding-20
    resource: https://arxiv.org/pdf/2206.06336v1#page=29
  - id: finding-21
    resource: https://arxiv.org/pdf/2206.06336v1#page=29
  - id: finding-22
    resource: https://arxiv.org/pdf/2206.06336v1#page=31

---

# Findings

- The authors propose using a language model as a shared interface for pretrained encoders that handle inputs such as text and images.[^finding-1]
- The authors report that METALM matched or outperformed specialized models across language and vision-language benchmarks for finetuning, zero-shot generalization, and few-shot learning.[^finding-2]
- METALM uses bidirectional encoders to represent selected input spans and a causal decoder to generate the remaining tokens.[^finding-3]
- The shared interface generates free-text predictions and supports conversations that continue across multiple turns.[^finding-4]
- The authors describe using in-context learning to adapt a finetuned METALM model to new tasks, drawing on what it learned from labeled data.[^finding-5]
- The authors evaluate multitask finetuning on 34 datasets across ten task clusters. METALM uses the same free-text output format for both language understanding and generation tasks.[^finding-6]
- The authors report that METALM outperformed GPT on nine of ten multitask finetuning clusters. The struct-to-text cluster was the exception.[^finding-7]
- The authors report that METALM improved matched MNLI validation accuracy by 3.4 points over GPT in single-task finetuning while updating fewer parameters.[^finding-8]
- The authors report that METALM matched or exceeded GPT on in-context learning overall and consistently improved on Winograd and sentence completion tasks.[^finding-9]
- The authors report that METALM scored 82.2 CIDEr on zero-shot COCO captioning, compared with 58.3 for VLKD and 14.6 for ZeroCap.[^finding-10]
- The authors report that METALM outperformed the comparison models on all three zero-shot image captioning datasets.[^finding-11]
- The authors report that adding in-context examples improved METALM's visual question answering scores on both VQAv2 and OK-VQA, with four examples yielding higher scores than one.[^finding-12]
- The authors report that fine-tuned METALM achieved the highest score among the listed models on OK-VQA, a benchmark that requires world knowledge.[^finding-13]
- The authors report that METALM jointly generated entailment labels and explanations on E-SNLI-VE and outperformed the comparison models on most explanation metrics.[^finding-14]
- The bibliography cites Flamingo as a visual language model for few-shot learning.[^finding-15]
- The bibliography cites SPICE as a metric that uses semantic propositions to evaluate image captions.[^finding-16]
- Kayser and colleagues introduced e-ViL as a dataset and benchmark for natural language explanations in vision-language tasks.[^finding-17]
- Marino and colleagues introduced OK-VQA, a visual question answering benchmark that requires external knowledge.[^finding-18]
- Suhr and colleagues presented a corpus for reasoning about natural language grounded in photographs.[^finding-19]
- The appendix documents the architecture and optimization settings used to pretrain the language-only METALM models.[^finding-20]
- The authors report that the language-only METALM pretraining corpus drew on 19 sources from The Pile.[^finding-21]
- The authors report that METALM outscored GPT on all five reading comprehension benchmarks listed, with SQuADv2 F1 scores of 84.1 for METALM and 72.0 for GPT.[^finding-22]

# Coverage

All extracted PDF text, by page. Includes references and appendices. All 11 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The publisher bibliography identifies the only registered revision, 2206.06336v1. [Citing source](https://link.springer.com/article/10.1007/s11280-024-01276-1#ref-CR236)

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=6).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=9).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=10).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=11).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=13).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=16).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=16).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=17).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=19).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=20).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=21).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=21).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=24).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=25).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=27).
[^finding-20]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=29).
[^finding-21]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=29).
[^finding-22]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2206.06336v1#page=31).
