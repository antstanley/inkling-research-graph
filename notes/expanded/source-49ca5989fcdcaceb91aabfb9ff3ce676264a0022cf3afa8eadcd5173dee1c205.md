---
type: Research Paper
title: "Scaling and evaluating sparse autoencoders"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2406.04093v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: af4f4901be724a4f1874b1dda311ecaea3c38dba3586bc61aec4b207b08a3352
reviewed_chunks: 10
extracted_characters: 86525
source_id: source-49ca5989fcdcaceb91aabfb9ff3ce676264a0022cf3afa8eadcd5173dee1c205
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2406.04093v1#page=3
  - id: finding-2
    resource: https://arxiv.org/pdf/2406.04093v1#page=3
  - id: finding-3
    resource: https://arxiv.org/pdf/2406.04093v1#page=5
  - id: finding-4
    resource: https://arxiv.org/pdf/2406.04093v1#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2406.04093v1#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2406.04093v1#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2406.04093v1#page=9
  - id: finding-8
    resource: https://arxiv.org/pdf/2406.04093v1#page=11
  - id: finding-9
    resource: https://arxiv.org/pdf/2406.04093v1#page=12
  - id: finding-10
    resource: https://arxiv.org/pdf/2406.04093v1#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/2406.04093v1#page=18
  - id: finding-12
    resource: https://arxiv.org/pdf/2406.04093v1#page=17
  - id: finding-13
    resource: https://arxiv.org/pdf/2406.04093v1#page=18
  - id: finding-14
    resource: https://arxiv.org/pdf/2406.04093v1#page=19
  - id: finding-15
    resource: https://arxiv.org/pdf/2406.04093v1#page=23
  - id: finding-16
    resource: https://arxiv.org/pdf/2406.04093v1#page=24
  - id: finding-17
    resource: https://arxiv.org/pdf/2406.04093v1#page=27
  - id: finding-18
    resource: https://arxiv.org/pdf/2406.04093v1#page=29
  - id: finding-19
    resource: https://arxiv.org/pdf/2406.04093v1#page=34
  - id: finding-20
    resource: https://arxiv.org/pdf/2406.04093v1#page=34

---

# Findings

- The authors report that TopK directly controls sparsity and improves the trade-off between reconstruction error and sparsity relative to baseline ReLU autoencoders.[^finding-1]
- The authors report that 7 percent of the latents in their 16 million latent autoencoder were inactive under their criterion.[^finding-2]
- The authors find that larger language models in the GPT-4 family require larger autoencoders to reach the same reconstruction error at fixed sparsity.[^finding-3]
- The authors report that substituting their 16 million latent autoencoder reconstruction into GPT-4 produced a language modeling loss comparable to that of a model trained with 10 percent of GPT-4's pretraining compute.[^finding-4]
- The authors report that token-pattern explanations for TopK models had more than 1.5 times the recall of comparable ReLU models, with a small drop in precision and higher F1 scores.[^finding-5]
- The authors find that removing individual autoencoder latents generally affected a smaller share of output logits than removing residual stream channels.[^finding-6]
- The authors report that refining activations improved reconstruction in both ReLU and TopK autoencoders and narrowed the performance gap between them.[^finding-7]
- The authors find that Multi-TopK generalizes better when more latents are active at test time than were active during training.[^finding-8]
- Lindsey and colleagues studied how autoencoder loss scales when it accounts for both reconstruction and sparsity.[^finding-9]
- Clark and colleagues used a bilinear fit to study scaling laws related to sparsity.[^finding-10]
- The authors report that adding the AuxK auxiliary loss increased computational cost by about 10 percent.[^finding-11]
- The authors report that the individual learning rate fits were especially noisy for GPT-4 and cite coarse learning rate sweeps as one reason.[^finding-12]
- The authors report that most of their experiments used batches of 131,072 tokens to take advantage of greater parallelism.[^finding-13]
- The authors report that AuxK eliminated almost all dead latents by the end of training.[^finding-14]
- The authors observed that some GPT-4 latents responded to the same concept across languages, while others responded to technical concepts such as algebraic rings.[^finding-15]
- The authors report that the logarithm of latent density was approximately Gaussian, while the logarithm of their measure of feature importance looked closer to a Laplace distribution.[^finding-16]
- The authors report that TopK achieved a higher Neuron2graph F1 score than ReLU. Its explanations had higher recall and lower precision.[^finding-17]
- The authors found that tokens at later positions were harder to reconstruct. In layers with large first-token residual stream norms, replacing first-token activations with their reconstructions worsened downstream loss despite lower normalized reconstruction error.[^finding-18]
- Tom Dupré la Tour trained the Gated and ProLU baselines and analyzed different layers and locations in GPT-2 small.[^finding-19]
- Henk Tillman worked on Neuron2graph explanations and language-model-based explainer scoring.[^finding-20]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 10 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2406.04093v1. [Citing source 1](https://arxiv.org/html/2405.00208v3#bib.bib133) [Citing source 2](https://arxiv.org/pdf/2405.00208v3#page=39).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=3).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=3).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=5).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=9).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=11).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=12).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=12).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=18).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=17).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=18).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=19).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=23).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=24).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=27).
[^finding-18]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=29).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=34).
[^finding-20]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2406.04093v1#page=34).
