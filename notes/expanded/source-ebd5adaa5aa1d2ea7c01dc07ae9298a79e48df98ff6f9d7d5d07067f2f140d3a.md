---
type: Research Paper
title: "Nearest Neighbor Pattern Classification"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf
tags: [academic, literature-review]
review_scope: "All extracted text of the 1967 IEEE paper on physical PDF pages 1\u20137 in native content order. Page 1 begins at the paper title, and page 7 stops after its last bibliography entry. These two physical pages also contain text belonging to adjacent articles. The historical scan has imperfect text encoding."
source_sha256: 0be35b195d2dd1b9c1e3ee0c88d1347a5e4af9ef7c59fc731712f1c4a2fce48c
reviewed_chunks: 3
extracted_characters: 25002
source_id: source-ebd5adaa5aa1d2ea7c01dc07ae9298a79e48df98ff6f9d7d5d07067f2f140d3a
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=1
  - id: finding-2
    resource: https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=1
  - id: finding-3
    resource: https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=3
  - id: finding-4
    resource: https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=3
  - id: finding-5
    resource: https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=6
  - id: finding-6
    resource: https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=7

---

# Findings

- Cover and Hart describe a classifier that assigns an unlabeled observation the category of its closest labeled sample.[^finding-1]
- Cover and Hart show that, under suitable smoothness conditions, the large-sample error of the nearest neighbor rule is at most twice the Bayes error.[^finding-2]
- Cover and Hart define Bayes risk as the minimum overall expected loss when the underlying statistics are known.[^finding-3]
- Cover and Hart prove that in a separable metric space, the nearest neighbor converges almost surely to the query point as the number of independent, identically distributed samples grows.[^finding-4]
- Cover and Hart extend their error bounds to multiple categories and show that the upper bound is attained when every category has the same observation density.[^finding-5]
- Cover and Hart show that no rule based on a fixed larger number of neighbors uniformly improves on the single nearest neighbor rule across all distributions at a given finite sample size.[^finding-6]

# Coverage

All extracted text of the 1967 IEEE paper on physical PDF pages 1–7 in native content order. Page 1 begins at the paper title, and page 7 stops after its last bibliography entry. These two physical pages also contain text belonging to adjacent articles. The historical scan has imperfect text encoding. All 3 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** Bishop gives Cover and Hart, the title, 1967 and pages 21–27. Its printed volume IT-11 differs from IEEE volume IT-13. The authors’ Stanford-hosted scan is the IEEE issue for DOI 10.1109/TIT.1967.1053964. Adjacent articles share the opening and ending physical pages. The extraction excludes those adjacent portions and preserves the historical scan’s imperfect character encoding. [Source evidence](https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf#page=735).

[^finding-1]: [Chunk 1 supporting passage](https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://isl.stanford.edu/~cover/papers/transIT/0021cove.pdf#page=7).
