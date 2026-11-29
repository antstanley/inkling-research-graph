---
type: Research Paper
title: "Delta Tuning: A Comprehensive Study of Parameter Efficient Methods for Pre-trained Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2203.06904v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 49bc91757506dc1ffa67613f3c5d5fb8fb0cfa8d94b5fca66ddf043b34870409
reviewed_chunks: 19
extracted_characters: 176658
source_id: source-c36b1f66cbb38f0531cc477834c51db9cbf783cef0fbdaba96068fdefa91cb1b
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2203.06904v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2203.06904v2#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2203.06904v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2203.06904v2#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2203.06904v2#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2203.06904v2#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2203.06904v2#page=9
  - id: finding-8
    resource: https://arxiv.org/pdf/2203.06904v2#page=10
  - id: finding-9
    resource: https://arxiv.org/pdf/2203.06904v2#page=11
  - id: finding-10
    resource: https://arxiv.org/pdf/2203.06904v2#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/2203.06904v2#page=13
  - id: finding-12
    resource: https://arxiv.org/pdf/2203.06904v2#page=14
  - id: finding-13
    resource: https://arxiv.org/pdf/2203.06904v2#page=17
  - id: finding-14
    resource: https://arxiv.org/pdf/2203.06904v2#page=17
  - id: finding-15
    resource: https://arxiv.org/pdf/2203.06904v2#page=18
  - id: finding-16
    resource: https://arxiv.org/pdf/2203.06904v2#page=20
  - id: finding-17
    resource: https://arxiv.org/pdf/2203.06904v2#page=20
  - id: finding-18
    resource: https://arxiv.org/pdf/2203.06904v2#page=23
  - id: finding-19
    resource: https://arxiv.org/pdf/2203.06904v2#page=24
  - id: finding-20
    resource: https://arxiv.org/pdf/2203.06904v2#page=24
  - id: finding-21
    resource: https://arxiv.org/pdf/2203.06904v2#page=28
  - id: finding-22
    resource: https://arxiv.org/pdf/2203.06904v2#page=30
  - id: finding-23
    resource: https://arxiv.org/pdf/2203.06904v2#page=30
  - id: finding-24
    resource: https://arxiv.org/pdf/2203.06904v2#page=31
  - id: finding-25
    resource: https://arxiv.org/pdf/2203.06904v2#page=33
  - id: finding-26
    resource: https://arxiv.org/pdf/2203.06904v2#page=33
  - id: finding-27
    resource: https://arxiv.org/pdf/2203.06904v2#page=34
  - id: finding-28
    resource: https://arxiv.org/pdf/2203.06904v2#page=36
  - id: finding-29
    resource: https://arxiv.org/pdf/2203.06904v2#page=37
  - id: finding-30
    resource: https://arxiv.org/pdf/2203.06904v2#page=38
  - id: finding-31
    resource: https://arxiv.org/pdf/2203.06904v2#page=39
  - id: finding-32
    resource: https://arxiv.org/pdf/2203.06904v2#page=39
  - id: finding-33
    resource: https://arxiv.org/pdf/2203.06904v2#page=41
  - id: finding-34
    resource: https://arxiv.org/pdf/2203.06904v2#page=43
  - id: finding-35
    resource: https://arxiv.org/pdf/2203.06904v2#page=43
  - id: finding-36
    resource: https://arxiv.org/pdf/2203.06904v2#page=46
  - id: finding-37
    resource: https://arxiv.org/pdf/2203.06904v2#page=47
  - id: finding-38
    resource: https://arxiv.org/pdf/2203.06904v2#page=47

---

# Findings

- Delta tuning adapts a pre-trained language model by updating a small share of its parameters, reducing computation and storage costs.[^finding-1]
- The authors report comparing representative delta tuning methods across more than 100 natural language processing tasks.[^finding-2]
- In their survey of 1,000 papers, the authors found that experimental use of models with more than one billion parameters ranged from 0.5 to 4 percent across the five conference venues.[^finding-3]
- The authors report that conventional fine-tuning outperformed the delta tuning methods they evaluated on performance and convergence, with no single delta tuning method consistently leading the group.[^finding-4]
- The Transformer decoder uses a mask to keep attention from looking ahead to positions that have yet to be decoded.[^finding-5]
- The authors group delta tuning methods by whether they add trainable components, select existing parameters to update, or express existing parameters in a more compact form.[^finding-6]
- The authors describe how representations from task-specific adapters can be combined to transfer knowledge across tasks.[^finding-7]
- The authors report that their experiments across datasets confirmed slower convergence for soft prompts than for full fine-tuning and other delta tuning methods.[^finding-8]
- Aghajanyan and colleagues report that a reparameterization with thousands of dimensions recovered over 85 percent of full fine-tuning performance.[^finding-9]
- Qin and colleagues report that tuning 250 parameters in a shared subspace recovered 97 percent of full prompt-tuning performance on seen tasks and 83 percent on unseen tasks.[^finding-10]
- The authors relate the gap between delta tuning and full fine-tuning to the quality of the low-dimensional approximation, the conditioning of the objective, and the stability of training.[^finding-11]
- The authors describe a common view of adapters, prefix tuning, and LoRA in which each method makes low-dimensional changes to the model's data flow.[^finding-12]
- The authors frame delta tuning for text classification as a discrete-time control problem in which trainable delta parameters steer a pretrained model toward task-specific predictions.[^finding-13]
- The authors benchmarked four delta tuning methods and full fine-tuning on over 100 tasks spanning classification, question answering, and conditional generation.[^finding-14]
- The authors report that full fine-tuning scored highest on average with the base T5 model, followed by LoRA, adapters, prefix tuning, and prompt tuning.[^finding-15]
- The authors report that full fine-tuning converged fastest in their comparison, adapters and LoRA converged at roughly the same rate, and prefix tuning converged more slowly.[^finding-16]
- The authors report that delta tuning saved up to three quarters of GPU memory at small batch sizes and at least one third at a batch size of 64.[^finding-17]
- In RoBERTa Large experiments, the authors found that adding BitFit generally improved average GLUE performance, while adding prompt tuning generally reduced it.[^finding-18]
- The authors found that individual delta tuning methods had smaller gaps between training and development scores than full fine-tuning, while combining methods generally widened those gaps.[^finding-19]
- The authors report that manual templates consistently improved average GLUE performance for T5 Base across the tested tuning configurations.[^finding-20]
- The authors report that tuned parameters generally transferred well between tasks in the same category and performed poorly across categories.[^finding-21]
- The authors report that the tested delta tuning methods converged faster and performed better on MNLI, QNLI, and SST-2 as T5 model size increased.[^finding-22]
- The authors describe how the small storage footprint of tuned delta parameters makes it easier for practitioners to share checkpoints.[^finding-23]
- The authors discuss delta tuning as a way to help preserve previously learned language abilities when a model is adapted to new tasks.[^finding-24]
- The authors report that delta tuning can substantially reduce computational cost, although it tends to take longer to converge and the convergence gap diminishes as model size increases.[^finding-25]
- The authors find limited evidence about how delta tuning affects the harms of pretrained language models and caution that adapted models may inherit biases from their base models.[^finding-26]
- Boratko and colleagues introduce ProtoQA, a question answering dataset designed to evaluate commonsense reasoning.[^finding-27]
- Gliwa and colleagues present SAMSum, a human-annotated dialogue dataset for abstractive summarization.[^finding-28]
- Edward Hu and colleagues introduce LoRA, a method that uses low-rank updates to adapt large language models.[^finding-29]
- Khot and colleagues introduce SciTail, a textual entailment dataset derived from science question answering.[^finding-30]
- Chin-Yew Lin presents ROUGE as a package for automatically evaluating summaries.[^finding-31]
- Liu and colleagues survey prompting methods used in natural language processing.[^finding-32]
- Pfeiffer and colleagues present AdapterFusion as a way to combine tasks for transfer learning.[^finding-33]
- Tafjord and colleagues introduce Quarel, a dataset and models for answering questions about qualitative relationships.[^finding-34]
- Wang and colleagues present GLUE as a benchmark and analysis platform for natural language understanding.[^finding-35]
- The authors report that prompt tuning converged much more slowly than the other tuning methods they compared.[^finding-36]
- The authors report evaluating cross-task transfer across 12 tasks in five categories, including sentiment analysis, question answering, and summarization.[^finding-37]
- The authors compare the share of parameters updated by six tuning methods across three model sizes.[^finding-38]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 19 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2203.06904v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2404.13501v1#bib.bib81) [Citing source 2](https://arxiv.org/pdf/2404.13501v1#page=33).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=9).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=10).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=11).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=12).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=13).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=14).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=17).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=17).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=18).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=20).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=20).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=23).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=24).
[^finding-20]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=24).
[^finding-21]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=28).
[^finding-22]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=30).
[^finding-23]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=30).
[^finding-24]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=31).
[^finding-25]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=33).
[^finding-26]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=33).
[^finding-27]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=34).
[^finding-28]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=36).
[^finding-29]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=37).
[^finding-30]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=38).
[^finding-31]: [Chunk 16 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=39).
[^finding-32]: [Chunk 16 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=39).
[^finding-33]: [Chunk 17 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=41).
[^finding-34]: [Chunk 17 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=43).
[^finding-35]: [Chunk 18 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=43).
[^finding-36]: [Chunk 18 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=46).
[^finding-37]: [Chunk 19 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=47).
[^finding-38]: [Chunk 19 supporting passage](https://arxiv.org/pdf/2203.06904v2#page=47).
