---
type: Research Paper
title: "Diffusion Models With Learned Adaptive Noise"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2312.13236v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 7c2d9f7c1da8ec0256f7361c3961835185236617136506fb03b6b16472808e04
reviewed_chunks: 10
extracted_characters: 85922
source_id: source-fbc5ffb910a35ca71cc8ec6a7728efeae42b62e353c6cc10c09db7e9d262b31f
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2312.13236v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2312.13236v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2312.13236v1#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2312.13236v1#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2312.13236v1#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2312.13236v1#page=8
  - id: finding-7
    resource: https://arxiv.org/pdf/2312.13236v1#page=9
  - id: finding-8
    resource: https://arxiv.org/pdf/2312.13236v1#page=13
  - id: finding-9
    resource: https://arxiv.org/pdf/2312.13236v1#page=14
  - id: finding-10
    resource: https://arxiv.org/pdf/2312.13236v1#page=17
  - id: finding-11
    resource: https://arxiv.org/pdf/2312.13236v1#page=18
  - id: finding-12
    resource: https://arxiv.org/pdf/2312.13236v1#page=22
  - id: finding-13
    resource: https://arxiv.org/pdf/2312.13236v1#page=22
  - id: finding-14
    resource: https://arxiv.org/pdf/2312.13236v1#page=25
  - id: finding-15
    resource: https://arxiv.org/pdf/2312.13236v1#page=30
  - id: finding-16
    resource: https://arxiv.org/pdf/2312.13236v1#page=32
  - id: finding-17
    resource: https://arxiv.org/pdf/2312.13236v1#page=35
  - id: finding-18
    resource: https://arxiv.org/pdf/2312.13236v1#page=38
  - id: finding-19
    resource: https://arxiv.org/pdf/2312.13236v1#page=38

---

# Findings

- MuLAN learns to apply Gaussian noise at different rates across an image. The authors argue that learning the noise process can tighten the lower bound on marginal likelihood.[^finding-1]
- The authors report improved density estimation on CIFAR-10 and ImageNet, with less than half the training time of previous methods.[^finding-2]
- The forward process uses a per-pixel noise schedule that can adapt to spatial differences and image-level features.[^finding-3]
- The authors use a low-dimensional auxiliary latent variable to give the forward and reverse diffusion processes a shared representation of the image.[^finding-4]
- The authors explain that the auxiliary latent variable supplies context during training and can be sampled at generation time, making the noise parameterization usable at both stages.[^finding-5]
- The authors report that replacing the learned multivariate schedule with either scalar alternative worsened the CIFAR-10 result to 2.65 bits per dimension, matching the VDM baseline.[^finding-6]
- The authors observed more variation early in the learned noise schedule and found no human-interpretable patterns in their visualizations and synthetic-data experiments.[^finding-7]
- The appendix describes standard Gaussian diffusion as a forward process that progressively adds noise and a reverse process that uses a neural network to estimate the original input.[^finding-8]
- The authors decompose the negative variational lower bound into reconstruction, diffusion, and prior losses, with the diffusion loss depending on the noise schedule.[^finding-9]
- The authors interpret the multivariate diffusion loss as work along a trajectory and argue from thermodynamics that the noise schedule can affect model log likelihood.[^finding-10]
- The authors distinguish context available at inference, such as class labels, from context derived from the original input. For the latter, they use a neural network to approximate the missing context during denoising.[^finding-11]
- The authors report that the variational lower bound worsened as they increased the number of timesteps for the input-conditioned model, while it improved with more timesteps for VDM and MULAN.[^finding-12]
- On the CIFAR-10 test set, the authors report 2.59 bits per dimension for velocity parameterization after 8 million training steps and 2.60 for noise parameterization after 10 million steps.[^finding-13]
- The authors show that the vectorized diffusion loss recovers the VDM loss when all dimensions share a signal-to-noise schedule that is independent of the latent variable.[^finding-14]
- The authors report greater spatial variation in the learned noise schedule for frequency-modified CIFAR-10 images. The two frequency subsections give opposite accounts of how variation across images changed.[^finding-15]
- Compared with standard CIFAR-10, the authors report that MULAN's learned noise schedules varied slightly more across pixels and less across images in both the intensity and masking experiments.[^finding-16]
- The authors used a variational lower bound and a probability flow method to estimate likelihood in bits per dimension.[^finding-17]
- With 20 importance samples, the authors report likelihood estimates of 2.55 for CIFAR-10 and 3.67 for ImageNet, down from 2.59 and 3.71 with a single sample.[^finding-18]
- The authors describe MULAN as a noise schedule that can be integrated into diffusion models and compare its components with those of other methods.[^finding-19]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 10 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The source citation identifies the arXiv family 2312.13236. The review covers v1 as a representative. [Citing source](https://www.proceedings.com/content/079/079017-4135open.pdf#page=13).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=5).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=8).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=9).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=13).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=14).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=17).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=18).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=22).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=22).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=25).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=30).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=32).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=35).
[^finding-18]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=38).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2312.13236v1#page=38).
