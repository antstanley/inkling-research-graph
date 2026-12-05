---
type: Research Paper
title: "Sparse Autoencoders Find Highly Interpretable Features in Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2309.08600v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 0475237e835c07738a74b2f372f0b7aa33ac047dce6affd49bb750dc4009e661
reviewed_chunks: 6
extracted_characters: 48907
source_id: source-f53df2dba686ccbebf6bdca373f6c13a26c35606f7caa005071ab8c4abd6b3f7
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2309.08600v3#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2309.08600v3#page=3
  - id: finding-3
    resource: https://arxiv.org/pdf/2309.08600v3#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2309.08600v3#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2309.08600v3#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2309.08600v3#page=9
  - id: finding-7
    resource: https://arxiv.org/pdf/2309.08600v3#page=12
  - id: finding-8
    resource: https://arxiv.org/pdf/2309.08600v3#page=12
  - id: finding-9
    resource: https://arxiv.org/pdf/2309.08600v3#page=13
  - id: finding-10
    resource: https://arxiv.org/pdf/2309.08600v3#page=13
  - id: finding-11
    resource: https://arxiv.org/pdf/2309.08600v3#page=18

---

# Findings

- The authors train sparse autoencoders to reconstruct language model activations from a small subset of learned directions at a time. Those directions form a feature dictionary.[^finding-1]
- The authors measure interpretability by how closely activation predictions based on a feature’s plain-language explanation correlate with its measured activations on other text samples.[^finding-2]
- Using 150 features per method, the authors report higher average automated interpretability scores for sparse dictionary features in earlier residual stream layers. The scores were comparable to independent component analysis in layer four, and the authors found minimal improvement in the final layer.[^finding-3]
- The authors report that sparse dictionary features localized the model’s indirect object identification behavior more precisely than principal components. They matched a given level of output change using fewer feature adjustments and a smaller overall edit.[^finding-4]
- The authors use token activation histograms to examine punctuation features. They report that different learned features respond to apostrophes in different linguistic contexts.[^finding-5]
- The authors report that substituting the sparse reconstruction for layer two residual stream activations in Pythia-70M raised perplexity on the Pile from 25 to 40, indicating that the reconstruction lost information relevant to prediction.[^finding-6]
- The authors describe an automated score based on agreement between simulated and measured feature activations. Their usual scoring mix includes both high-activation and randomly selected text fragments.[^finding-7]
- The authors report a smooth tradeoff between sparsity and reconstruction accuracy as they vary the sparsity penalty.[^finding-8]
- The authors report that learned features retained an interpretability advantage even in dictionaries smaller than the underlying basis. They found that larger dictionaries explained more activation variance while individual features remained similarly interpretable.[^finding-9]
- The authors recalculated interpretability scores using only randomly sampled text fragments. They report that scores fell compared with a mix of random and top-activating fragments, but learned features still outperformed the baselines, especially in early layers.[^finding-10]
- The authors capped the number of PCA and ICA directions active per data point using the average number of active sparse coding features for each layer. They report that this adjustment explained only a small fraction of the interpretability score improvement.[^finding-11]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 6 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2309.08600v3 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2405.00208v3#bib.bib87) [Citing source 2](https://arxiv.org/pdf/2405.00208v3#page=37).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=3).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=9).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=12).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=12).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=13).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=13).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2309.08600v3#page=18).
