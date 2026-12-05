---
type: Research Paper
title: "Microsoft COCO: Common Objects in Context"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1405.0312v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices."
source_sha256: 8aa9bb94d92823502723a8380de5028d96196760589217e8df01538b1404b61a
reviewed_chunks: 6
extracted_characters: 51664
source_id: source-dfb3a8d31f41bf7bec2766faf5c2cdcfbb2c0f8574109141d0811df68aa47a4c
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1405.0312v2#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1405.0312v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1405.0312v2#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/1405.0312v2#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/1405.0312v2#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/1405.0312v2#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/1405.0312v2#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/1405.0312v2#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/1405.0312v2#page=11
  - id: finding-10
    resource: https://arxiv.org/pdf/1405.0312v2#page=11
  - id: finding-11
    resource: https://arxiv.org/pdf/1405.0312v2#page=14

---

# Findings

- The authors designed MS COCO around everyday scenes to support recognition from noncanonical viewpoints, reasoning about objects in context, and precise localization through per-instance segmentation.[^finding-1]
- The authors report 2.5 million labeled instances across 328,000 images and 91 categories. They report 7.7 instances per image for MS COCO, compared with 3.0 for ImageNet and 2.3 for PASCAL.[^finding-2]
- The authors selected 91 common categories with distinct, countable instances and used object and scene pairings to collect 328,000 images rich in context and varied viewpoints.[^finding-3]
- Crowd workers labeled the categories present, located individual instances, and segmented them. The authors used instance masks to support pixel-level evaluation of localization.[^finding-4]
- The authors report that five crowd workers together achieved category-labeling recall comparable to most experts. Expert recall ranged from 65 to 80 percent under a reference standard that accepted any category flagged by at least one expert.[^finding-5]
- The authors report averages of 3.5 categories and 7.7 instances per image. They allocated 164,000 images to training and 82,000 each to validation and testing.[^finding-6]
- The authors report that the PASCAL-trained detector averaged 29.6 AP on PASCAL VOC and 16.9 AP on COCO. The COCO-trained detector averaged 26.8 AP on PASCAL VOC and 19.1 AP on COCO, a smaller cross-dataset gap.[^finding-7]
- The authors measured segmentation overlap only for detections whose bounding boxes reached at least 50 percent intersection over union with the reference boxes. Their baseline showed that a well-aligned box could still yield a mask that missed object detail.[^finding-8]
- The authors selected 91 object categories from 271 candidates and used 40 scene categories, evenly split between indoor and outdoor settings, to help collect images of objects in context.[^finding-9]
- Workers labeled object categories, located individual instances, and outlined them with polygonal masks. By May 1, 2014, the authors reported 590,000 instance masks across 55 categories and a collection rate of about 25,000 masks per day.[^finding-10]
- The references cite prior work on dataset bias, object detection, image segmentation, and crowdsourced annotation. This chunk contains no evaluation results for the dataset itself.[^finding-11]

# Coverage

All extracted PDF text, by page. Includes references and appendices. All 6 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** Reference [19] of the publisher’s ECCV chapter bibliography gives the eight-author 2014 CoRR version. Both 2014 arXiv revisions carry that byline, and the citation does not identify a revision. This review covers the exact July 2014 PDF as a family representative. [PDF bibliography 1](https://arxiv.org/pdf/1412.2306v1#page=10).

**Bibliography.** 51 entries appear on physical pages 13–14. Reference [14] carries across physical pages 13–14. The [ECCV bibliography](https://link.springer.com/chapter/10.1007/978-3-319-10602-1_48#ref-CR19) supplies a separate earlier-depth witness to the eight-author preprint family. This arXiv PDF cites the ECCV paper at reference [19]. [Reviewed bibliography](https://arxiv.org/pdf/1405.0312v2#page=13).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=7).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=11).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=11).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1405.0312v2#page=14).
