---
type: Research Paper
title: "RAR: Retrieving And Ranking Augmented MLLMs for Visual Recognition"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2403.13805v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. Invalid character encodings appear as replacement characters."
source_sha256: e583613443f67c4bb92417ea39a24add2e17c1f3eaad35da6665bfcbfd230fe4
reviewed_chunks: 9
extracted_characters: 76887
source_id: source-fad62e519e289b43c32b043ccdf3f1e8e1a27e6ffc64cc3ea44fbcbfabd013a5
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2403.13805v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2403.13805v1#page=3
  - id: finding-3
    resource: https://arxiv.org/pdf/2403.13805v1#page=6
  - id: finding-4
    resource: https://arxiv.org/pdf/2403.13805v1#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2403.13805v1#page=9
  - id: finding-6
    resource: https://arxiv.org/pdf/2403.13805v1#page=10
  - id: finding-7
    resource: https://arxiv.org/pdf/2403.13805v1#page=11
  - id: finding-8
    resource: https://arxiv.org/pdf/2403.13805v1#page=12
  - id: finding-9
    resource: https://arxiv.org/pdf/2403.13805v1#page=14
  - id: finding-10
    resource: https://arxiv.org/pdf/2403.13805v1#page=14
  - id: finding-11
    resource: https://arxiv.org/pdf/2403.13805v1#page=19
  - id: finding-12
    resource: https://arxiv.org/pdf/2403.13805v1#page=20
  - id: finding-13
    resource: https://arxiv.org/pdf/2403.13805v1#page=22
  - id: finding-14
    resource: https://arxiv.org/pdf/2403.13805v1#page=24
  - id: finding-15
    resource: https://arxiv.org/pdf/2403.13805v1#page=27
  - id: finding-16
    resource: https://arxiv.org/pdf/2403.13805v1#page=26
  - id: finding-17
    resource: https://arxiv.org/pdf/2403.13805v1#page=28
  - id: finding-18
    resource: https://arxiv.org/pdf/2403.13805v1#page=28

---

# Findings

- RAR uses CLIP to retrieve candidate categories and a multimodal large language model to rank them, helping distinguish similar classes in large vocabularies.[^finding-1]
- The authors report that RAR improved average classification accuracy by 6.2 percentage points across 11 datasets in the four-shot setting.[^finding-2]
- The multimodal retriever stores CLIP image and text embeddings in external memory. In some zero-shot settings, it stores only text embeddings because image embeddings are unavailable.[^finding-3]
- For object detection, the authors crop proposed regions and blur surrounding areas to help the model focus on the object of interest.[^finding-4]
- The authors explore in-context learning as an alternative to fine-tuning, using an example to guide the model in ranking retrieved image categories.[^finding-5]
- Across five fine-grained recognition datasets, the authors report that RAR achieved the highest average clustering accuracy at 58.5 percent and semantic similarity accuracy at 65.3 percent among the methods evaluated.[^finding-6]
- Across 11 datasets, the authors report that RAR raised average top-one accuracy from 57.0 to 63.2 percent with four examples per class and from 63.0 to 69.8 percent with eight examples per class, compared with CLIP plus nearest-neighbor retrieval.[^finding-7]
- For zero-shot object recognition, the authors report that RAR with InternLM-XC2 improved overall average precision by 6.4 percentage points over RegionCLIP on LVIS and by 1.5 points over CLIP on V3Det.[^finding-8]
- The authors report that QWen-VL averaged 82.7 percent accuracy after fine-tuning on FGVC-Aircraft and 82.0 percent after fine-tuning on Stanford Cars.[^finding-9]
- The authors report that fine-tuning on FGVC-Aircraft improved ranking accuracy over in-context learning on nearly all evaluated datasets for both QWen-VL and InternLM-XC2.[^finding-10]
- The authors used seven common and seven fine-grained image classification datasets, along with two large-vocabulary object detection datasets.[^finding-11]
- The authors describe LVIS as a long-tailed benchmark with about two million instance segmentation annotations spanning more than a thousand object classes.[^finding-12]
- In the dog classification example, GPT-4V ranked Chihuahua first and cited the dog's small stature, prominent ears, and facial features.[^finding-13]
- The authors report that one-shot RAR with LLaVA1.5 averaged 50.7 percent top-1 accuracy across 11 datasets, compared with 43.3 percent for CLIP+KNN.[^finding-14]
- The authors report that in the four-shot setting, RAR with LLaVA1.5 averaged 82.1 percent top-5 accuracy across 11 datasets, compared with 80.8 percent for CLIP+KNN.[^finding-15]
- The authors found that CLIP+KNN exceeded 90 percent top-10 accuracy on four of six datasets, while the multimodal models had increasing difficulty ranking candidates as their lists grew.[^finding-16]
- The authors report that even 7B multimodal language models outperformed GPT-4V across multiple image classification datasets when integrated into the RAR pipeline.[^finding-17]
- The authors report that blurring improved zero-shot region classification accuracy and that the most effective crop scale varied with object size.[^finding-18]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. Invalid character encodings appear as replacement characters. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The source citation identifies the arXiv family 2403.13805. The review covers v1 as a representative. [Citing source](https://www.proceedings.com/content/079/079017-1348open.pdf#page=13).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=3).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=6).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=9).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=10).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=11).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=12).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=14).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=14).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=19).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=20).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=22).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=24).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=27).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=26).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=28).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2403.13805v1#page=28).
