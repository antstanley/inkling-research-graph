---
type: Research Paper
title: "Scaling Vision Transformers"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2106.04560v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 9b621bbde887861f32185a466bb18208ca486fd650461af3eab4b54433566e18
reviewed_chunks: 9
extracted_characters: 75583
source_id: source-cd498bc03b0af04e484f2bfc51ea1bad24a36042f453cfccd9dc895369bac54e
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2106.04560v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2106.04560v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2106.04560v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2106.04560v2#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2106.04560v2#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2106.04560v2#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2106.04560v2#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/2106.04560v2#page=11
  - id: finding-9
    resource: https://arxiv.org/pdf/2106.04560v2#page=12
  - id: finding-10
    resource: https://arxiv.org/pdf/2106.04560v2#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/2106.04560v2#page=17
  - id: finding-12
    resource: https://arxiv.org/pdf/2106.04560v2#page=24
  - id: finding-13
    resource: https://arxiv.org/pdf/2106.04560v2#page=31
  - id: finding-14
    resource: https://arxiv.org/pdf/2106.04560v2#page=31

---

# Findings

- The authors report 90.45% top-1 ImageNet accuracy for their two-billion-parameter Vision Transformer and 84.86% with ten examples per class.[^finding-1]
- The authors found that their largest Vision Transformers continued to improve as training data grew from one billion to three billion images, while smaller models such as Ti/16 saw little benefit from more data.[^finding-2]
- The authors report that Ti/16 needed to see nearly 100 times as many training images as L/16 to match its 10-shot performance. The ratio fell to about 20 when the models were fine-tuned.[^finding-3]
- The authors found that the scaling law with saturation at both ends still described performance on the smaller public ImageNet-21k dataset.[^finding-4]
- The authors report that switching from JFT-300M to JFT-3B improved ImageNet transfer by about one percentage point for both small and large models.[^finding-5]
- The authors report that their modified Adafactor optimizer added memory overhead equal to half the space occupied by model parameters and performed on par with or slightly better than Adam.[^finding-6]
- The authors describe newer Vision Transformer variants that use fewer parameters and require less computation.[^finding-7]
- The authors report similar few-shot scaling patterns on Oxford IIIT Pets, CIFAR-100, and Caltech-UCSD Birds.[^finding-8]
- The authors report that increasing image resolution and patch size together while holding token count fixed produced only small differences in ImageNet ten-shot scores.[^finding-9]
- The authors relate few-shot error to total training compute across four datasets and note that the fitted scaling law shows visible deviations on the Pets benchmark.[^finding-10]
- For the B/32 model trained on 30 million images, the authors report that ten-shot ImageNet accuracy rose from 34.8 percent at 20,000 steps to 67.3 percent at 4 million steps.[^finding-11]
- For ViT-B/16 trained on one billion images, the authors report that ImageNet accuracy rose from 73.2 percent at 20,000 steps to 86.8 percent at 4 million steps. ImageNet V2 and ImageNet ReaL scores also rose between those checkpoints.[^finding-12]
- For the 1B entries, the authors report increases in all three trailing values across the 120K, 400K, and 1.2M rows.[^finding-13]
- For the 3B entries, the authors report higher values in all three trailing columns for the 30K row than for the 20K row.[^finding-14]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2106.04560v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=213).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=7).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=11).
[^finding-9]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=12).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=12).
[^finding-11]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=17).
[^finding-12]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=24).
[^finding-13]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=31).
[^finding-14]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2106.04560v2#page=31).
