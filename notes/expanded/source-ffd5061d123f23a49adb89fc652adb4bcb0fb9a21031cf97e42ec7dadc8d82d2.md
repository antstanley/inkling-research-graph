---
type: Research Paper
title: "Digi-Q: Learning VLM Q-Value Functions for Training Device-Control Agents"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2502.15760v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 6f739470ee3db8159c97578008ec8e85f07c9238b7d116a7e94949915ada02a1
reviewed_chunks: 9
extracted_characters: 76518
source_id: source-ffd5061d123f23a49adb89fc652adb4bcb0fb9a21031cf97e42ec7dadc8d82d2
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2502.15760v1#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2502.15760v1#page=3
  - id: finding-3
    resource: https://arxiv.org/pdf/2502.15760v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2502.15760v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2502.15760v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/2502.15760v1#page=7
  - id: finding-7
    resource: https://arxiv.org/pdf/2502.15760v1#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/2502.15760v1#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2502.15760v1#page=12
  - id: finding-10
    resource: https://arxiv.org/pdf/2502.15760v1#page=11
  - id: finding-11
    resource: https://arxiv.org/pdf/2502.15760v1#page=15
  - id: finding-12
    resource: https://arxiv.org/pdf/2502.15760v1#page=19
  - id: finding-13
    resource: https://arxiv.org/pdf/2502.15760v1#page=20
  - id: finding-14
    resource: https://arxiv.org/pdf/2502.15760v1#page=21
  - id: finding-15
    resource: https://arxiv.org/pdf/2502.15760v1#page=22
  - id: finding-16
    resource: https://arxiv.org/pdf/2502.15760v1#page=25
  - id: finding-17
    resource: https://arxiv.org/pdf/2502.15760v1#page=25

---

# Findings

- Digi-Q studies whether a vision-language model can learn to estimate the value of Android device actions from historical data, reducing the need to collect new interactions during training.[^finding-1]
- The authors report a 21.2% relative improvement over the best prior offline method on Android-in-the-Wild device-control tasks.[^finding-2]
- The benchmark uses an Android emulator and natural-language tasks. A proprietary model makes a binary judgment about task completion, and the research aims to learn action values from a fixed collection of past interactions.[^finding-3]
- The authors identify privacy as a barrier to collecting fresh interaction data and describe large-model value learning as potentially unstable and computationally inefficient.[^finding-4]
- The authors found that an off-the-shelf vision-language model could answer questions about a scene yet often struggled to predict the effects of actions. Digi-Q adapts the model's representations to capture features relevant to those effects.[^finding-5]
- Digi-Q learns action values using frozen model representations. The authors report that the value-learning stage trains only 1% of the vision-language model's parameters.[^finding-6]
- The authors report mean test success rates of 71.2% on Android-in-the-Wild General and 58.0% on Web Shopping for offline Digi-Q. They report an average relative improvement of 21.2% over offline DigiRL across the two subsets.[^finding-7]
- Some baseline scores came from March 2024. The authors identify changes in the Web Shopping evaluation environment as a limitation when comparing results collected at different times.[^finding-8]
- On the Web Shopping test set, the authors report performance of 58.0% for Digi-Q, 37.5% for REINFORCE, and 19.4% for AWR, compared with 25.0% for the behavior policy. REINFORCE showed the highest variability among the variants.[^finding-9]
- The authors report that an off-the-shelf vision-language model reached 31.9% against a 25.0% behavior-policy baseline. Their qualitative analysis found that the model struggled to distinguish fine-grained differences between actions.[^finding-10]
- The references place Digi-Q in the context of offline reinforcement learning and multimodal agent evaluation. They include D4RL for data-driven reinforcement learning and VisualWebArena for evaluating agents on visual web tasks.[^finding-11]
- The authors compared critic accuracy against training compute on held-out trajectories from the AitW web-shopping subset. They report that Digi-Q achieved higher accuracy as compute increased, while end-to-end temporal-difference learning deteriorated beyond a point.[^finding-12]
- The authors used a 3-billion-parameter model for the compute comparison because end-to-end training was computationally intensive. They report manually labeling 483 states to evaluate agreement with human judgments.[^finding-13]
- The authors report collecting 1,296 offline training trajectories for both AitW benchmark subsets, Webshop and General.[^finding-14]
- The authors attribute some lower AitW Webshop scores relative to prior work to systematic environment errors, which limit direct comparisons across studies.[^finding-15]
- The authors document Digi-Q’s offline training settings for the General and Web Shopping subsets of the AitW benchmark. Where the table lists several settings, it marks the value selected after tuning in bold.[^finding-16]
- The authors describe a vision-language model that uses information from an input image to produce a binary response. This excerpt provides training settings and leaves aggregate performance unreported.[^finding-17]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The GUI-agent survey prints the sole arXiv identifier, the five authors and the registered title. The PDF title includes VLM before Q-Value. The review covers the official v1 PDF. [Source evidence](https://arxiv.org/html/2411.18279v12#bib.bib398) [Source evidence](https://arxiv.org/pdf/2411.18279v12#page=94).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=3).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=7).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=10).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=12).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=11).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=15).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=19).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=20).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=21).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=22).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=25).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2502.15760v1#page=25).
