---
type: Research Paper
title: "Convexity, Classification, and Risk Bounds"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices."
source_sha256: 24fe18a5be49c936bdb2bb859fdf13187fa4a947d79251405dd404dc3576e97d
reviewed_chunks: 8
extracted_characters: 69898
source_id: source-3a75f25ad5d0d89437cbd21c76b5d85c8e563dfb6df4ec2e44f8ffe6d7ff0d9b
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=1
  - id: finding-2
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=5
  - id: finding-3
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=4
  - id: finding-4
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=8
  - id: finding-5
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=12
  - id: finding-6
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=17
  - id: finding-7
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=19
  - id: finding-8
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=20
  - id: finding-9
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=26
  - id: finding-10
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=29
  - id: finding-11
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=32
  - id: finding-12
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=32
  - id: finding-13
    resource: https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=36

---

# Findings

- The authors show how excess surrogate risk can bound excess classification risk. Their bound is informative when the surrogate satisfies a pointwise form of Fisher consistency.[^finding-1]
- The authors isolate the error introduced by using a surrogate loss. They work with population expectations over all measurable functions to set aside finite-sample error and restrictions on the function class.[^finding-2]
- The authors show that a low-noise assumption can tighten the relationship between excess surrogate risk and excess classification risk.[^finding-3]
- The authors show that classification calibration is equivalent to a universal convergence guarantee. For any underlying distribution, approaching optimal surrogate risk then also brings classification risk toward the Bayes optimum.[^finding-4]
- The authors give sigmoid loss as a nonconvex example that still satisfies classification calibration.[^finding-5]
- The authors prove that a convex loss is classification-calibrated exactly when it is differentiable at zero and has a negative derivative there.[^finding-6]
- The authors prove that any classification-calibrated surrogate loss can be multiplied by a positive constant to upper-bound zero-one loss.[^finding-7]
- The authors show that a low-noise condition gives a bound relating excess classification risk to excess surrogate risk that is at least as tight as their general bound.[^finding-8]
- The authors use Lipschitz continuity and strict convexity to bound the second moment of excess loss in terms of its expectation.[^finding-9]
- The authors identify four losses that meet their requirements for fast convergence, including the exponential loss used in AdaBoost and the deviance used in logistic regression.[^finding-10]
- The authors derive the tightest uniform upper bound on excess misclassification risk in terms of excess surrogate risk for the setting they study.[^finding-11]
- The authors show that surrogate-risk consistency guarantees Bayes-risk consistency across population distributions precisely when the surrogate loss is classification-calibrated.[^finding-12]
- The bibliography cites Lugosi and Vayatis on Bayes risk consistency for regularized boosting and Zhang and Yu on convergence and consistency for boosting with early stopping.[^finding-13]

# Coverage

All extracted PDF text, by page. Includes references and appendices. All 8 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** Rasmussen and Williams cite Berkeley Technical Report 638. The department PDF prints report 638 and 4 November 2003. The reviewed report precedes the journal publication. [Citing bibliography](https://gaussianprocess.org/gpml/chapters/RW.pdf#page=241).

**Bibliography.** The 43 entries are located on physical pages 33–36. [PDF bibliography](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=33).

[^finding-1]: [Chunk 1 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=1).
[^finding-2]: [Chunk 2 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=5).
[^finding-3]: [Chunk 2 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=4).
[^finding-4]: [Chunk 3 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=8).
[^finding-5]: [Chunk 3 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=12).
[^finding-6]: [Chunk 4 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=17).
[^finding-7]: [Chunk 5 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=19).
[^finding-8]: [Chunk 5 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=20).
[^finding-9]: [Chunk 6 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=26).
[^finding-10]: [Chunk 6 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=29).
[^finding-11]: [Chunk 7 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=32).
[^finding-12]: [Chunk 7 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=32).
[^finding-13]: [Chunk 8 supporting passage](https://statistics.berkeley.edu/sites/default/files/tech-reports/638.pdf#page=36).
