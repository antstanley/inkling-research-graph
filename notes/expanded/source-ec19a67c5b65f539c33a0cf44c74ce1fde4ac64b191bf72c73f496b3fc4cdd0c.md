---
type: Research Paper
title: "Large Automatic Learning, Rule Extraction, and Generalization"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices."
source_sha256: 862614f8bfbc61ae569d0ff16d5bc6e2aeb184abc0d66ba52b6c267fb0b622be
reviewed_chunks: 12
extracted_characters: 111111
source_id: source-ec19a67c5b65f539c33a0cf44c74ce1fde4ac64b191bf72c73f496b3fc4cdd0c
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=1
  - id: finding-2
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=4
  - id: finding-3
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=4
  - id: finding-4
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=9
  - id: finding-5
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=10
  - id: finding-6
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=14
  - id: finding-7
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=14
  - id: finding-8
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=18
  - id: finding-9
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=21
  - id: finding-10
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=27
  - id: finding-11
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=29
  - id: finding-12
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=29
  - id: finding-13
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=32
  - id: finding-14
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=35
  - id: finding-15
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=36
  - id: finding-16
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=39
  - id: finding-17
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=39
  - id: finding-18
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=42
  - id: finding-19
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=43
  - id: finding-20
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=43
  - id: finding-21
    resource: https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=43

---

# Findings

- The authors propose measuring the information content of a learning task and estimating how efficiently a network extracts information from its training data.[^finding-1]
- The authors use a binary pattern classification task that asks whether the true bits form at least two contiguous groups.[^finding-2]
- The authors explain that a standard programmable logic array can implement parity, but its gate count grows exponentially with the number of input bits.[^finding-3]
- The authors show that a two-layer network can represent the clump-counting task with a hidden layer that grows linearly with the input length.[^finding-4]
- The authors explain that many weight configurations produce the same network behavior. Relabeling hidden units is one source of this symmetry.[^finding-5]
- The authors report learning time as the median number of passes through the training set. The median remains informative when some runs fail to memorize every training example.[^finding-6]
- The authors report that after they perturbed the geometric solution and resumed training, the network solved the task again with a different weight configuration.[^finding-7]
- The authors used the root mean square metric to measure distances between normalized weight configurations.[^finding-8]
- Figure 7 illustrates the authors’ definition of rule extraction, which scores how accurately a trained network applies the target rule to examples held out from training.[^finding-9]
- The authors explain that many Boolean functions can agree with the same training examples while producing different outputs on unseen inputs.[^finding-10]
- The authors use entropy to describe uncertainty over candidate functions and explain that duplicate training examples add no information beyond the first copy.[^finding-11]
- The authors use twenty questions to illustrate how evenly dividing the remaining possibilities yields one bit of information per question.[^finding-12]
- For the task of recognizing three or more clumps, the authors report a 3.3 percent rule extraction error rate with 800 training examples.[^finding-13]
- The authors describe clustering as a special case of rule extraction in which nearby inputs produce nearby outputs.[^finding-14]
- The authors identify input bit permutation as a symmetry of the network architecture. They argue that the same permutation makes the rule harder for humans to discover because it obscures the original geometric pattern.[^finding-15]
- The authors use curve fitting to illustrate how generalization extends beyond observed data points and averages out noise.[^finding-16]
- The authors show that when the data points nearly form pairs with the same horizontal coordinates, small changes in the data can produce large changes in the parameters of the best fitting parabola.[^finding-17]
- The authors argue that giving a network too many hidden units can increase its initial entropy and hinder rule extraction.[^finding-18]
- The authors report each data point from their one versus two clump experiment as the median of ten trials.[^finding-19]
- The authors describe a clustering baseline that used memorization examples as prototypes and classified held-out examples by a vote among the closest prototypes.[^finding-20]
- The authors identify the isolated high point in Figure 17 as a result from Table 4 obtained by adding stochastic weight decay under otherwise matching conditions.[^finding-21]

# Coverage

All extracted PDF text, by page. Includes references and appendices. All 12 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** LeCun et al.’s journal reference [4] identifies Denker and six coauthors, the 1987 Complex Systems volume, and print pages 877–922. The publisher’s 46-page scan preserves that range. The note covers the extracted OCR and the bibliography was checked against the printed pages. [PDF bibliography 1](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=10).

**Bibliography.** 44 entries appear on physical pages 44–46. The labels run from [1] to [44] on physical pages 44–46. Entries [41]–[44] are private-communication citations. The scan prints ‘19873’ in reference [24]. Reference [20] identifies the 1983 Science article on simulated annealing. [Reviewed bibliography](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=44).

[^finding-1]: [Chunk 1 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=4).
[^finding-4]: [Chunk 3 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=9).
[^finding-5]: [Chunk 3 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=10).
[^finding-6]: [Chunk 4 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=14).
[^finding-7]: [Chunk 4 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=14).
[^finding-8]: [Chunk 5 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=18).
[^finding-9]: [Chunk 6 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=21).
[^finding-10]: [Chunk 7 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=27).
[^finding-11]: [Chunk 7 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=29).
[^finding-12]: [Chunk 8 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=29).
[^finding-13]: [Chunk 8 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=32).
[^finding-14]: [Chunk 9 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=35).
[^finding-15]: [Chunk 9 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=36).
[^finding-16]: [Chunk 10 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=39).
[^finding-17]: [Chunk 10 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=39).
[^finding-18]: [Chunk 11 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=42).
[^finding-19]: [Chunk 11 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=43).
[^finding-20]: [Chunk 12 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=43).
[^finding-21]: [Chunk 12 supporting passage](https://content.wolfram.com/uploads/sites/13/2018/02/01-5-2.pdf#page=43).
