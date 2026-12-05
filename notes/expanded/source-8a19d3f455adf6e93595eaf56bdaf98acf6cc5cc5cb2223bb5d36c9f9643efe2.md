---
type: Research Paper
title: "Scalability in Perception for Autonomous Driving: Waymo Open Dataset"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1912.04838v7
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 3e6c712e0bb4bfedc8c67f106f69af60fd1eb40dc5d992ab724a84d04721a527
reviewed_chunks: 5
extracted_characters: 39476
source_id: source-8a19d3f455adf6e93595eaf56bdaf98acf6cc5cc5cb2223bb5d36c9f9643efe2
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1912.04838v7#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1912.04838v7#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1912.04838v7#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/1912.04838v7#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/1912.04838v7#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/1912.04838v7#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/1912.04838v7#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/1912.04838v7#page=8
  - id: finding-9
    resource: https://arxiv.org/pdf/1912.04838v7#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/1912.04838v7#page=9

---

# Findings

- The authors describe the Waymo Open Dataset as 1,150 scenes of 20 seconds each, with synchronized camera and LiDAR data and annotations in both modalities.[^finding-1]
- The authors report 76 square kilometers of effective geographic coverage for Waymo, compared with 5 for nuScenes and 1.6 for the Argoverse Tracking dataset.[^finding-2]
- The authors describe separately annotated 3D LiDAR boxes and 2D camera boxes, with two cumulative difficulty levels. Human annotators created the labels, which underwent multiple rounds of verification.[^finding-3]
- The authors report that daytime scenes dominate both the training and validation splits, with 646 and 160 daytime scenes, respectively. Both splits also include nighttime and dawn scenes.[^finding-4]
- The authors define fixed splits of 798 training scenes, 202 validation scenes, and 150 test scenes. The detection benchmark uses average precision and adds a heading-weighted variant for 3D detection.[^finding-5]
- The authors report that their camera-only 2D detection baseline scored 63.7 and 53.3 average precision for vehicles and 55.8 and 52.7 for pedestrians at difficulty Levels 1 and 2, respectively.[^finding-6]
- The authors report lower Level 2 heading-weighted average precision for 3D vehicle detection when training and validation used different geographic domains. Across the two validation domains, scores ranged from 42.5 to 44.0 for same-domain training?[^finding-7]
- The authors report that increasing the training subset from 10 percent to the full set raised Level 2 average precision from 29.7 to 49.8 for vehicles and from 39.5 to 53.0 for pedestrians.[^finding-8]
- The references cite Microsoft COCO, H3D, and ADE20K. The ADE20K citation concerns scene parsing.[^finding-9]
- The references cite PointNet for learning from point sets and VoxelNet for 3D object detection from point clouds. The excerpt is a bibliography, so it provides no benchmark design or aggregate results.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 1912.04838v7 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=205).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=8).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1912.04838v7#page=9).
