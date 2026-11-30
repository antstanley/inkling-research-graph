---
type: Research Paper
title: "Deep API Programmer: Learning to Program with APIs"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1704.04327v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 4aa29898f73d859bf201295cfaf4b905c8904e85b1247ed42d4e0bdf50ccc145
reviewed_chunks: 5
extracted_characters: 46051
source_id: source-aa4b2201a70629e14f2d2aec9bd82dcbc625f97cafda5d49d0c2f8aa3c1de49b
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1704.04327v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/1704.04327v1#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/1704.04327v1#page=2
  - id: finding-4
    resource: https://arxiv.org/pdf/1704.04327v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/1704.04327v1#page=6
  - id: finding-6
    resource: https://arxiv.org/pdf/1704.04327v1#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/1704.04327v1#page=6
  - id: finding-8
    resource: https://arxiv.org/pdf/1704.04327v1#page=7
  - id: finding-9
    resource: https://arxiv.org/pdf/1704.04327v1#page=9
  - id: finding-10
    resource: https://arxiv.org/pdf/1704.04327v1#page=12

---

# Findings

- DAPIP learns to synthesize string transformation programs from input and output examples. Its language combines regular expression, lookup, and transformation APIs with constant strings.[^finding-1]
- The authors evaluated DAPIP on synthetic tasks and 238 real-world FlashFill benchmarks. They report that it solved 45% of the FlashFill tasks and outperformed the enumerative search baseline.[^finding-2]
- The neural model uses input and output examples to score possible expansions of a program tree. The system returns the first candidate that matches the supplied examples.[^finding-3]
- The authors trained a regex-only model and a model with the full API library to assess how well the system learns different kinds of API compositions. The language uses a fixed set of constant strings.[^finding-4]
- With 100 samples, the authors report that the length-10 model solved 45% of FlashFill tasks with the regex-only language and 37% with the full API library. Uniform search solved 17% and 11%, respectively.[^finding-5]
- The authors found that only half of the FlashFill tasks were expressible within the regex-only language at the length-10 limit. The model solved 90% of that expressible subset.[^finding-6]
- Some neural program induction systems learn a task's behavior without returning an interpretable program. The authors note that training these systems separately for each task limits their generality.[^finding-7]
- Inference becomes harder as inputs and outputs grow longer and more complex. The authors propose splitting outputs into meaningful pieces and synthesizing smaller programs for those pieces.[^finding-8]
- DAPIP infers programs from input and output examples by nesting API calls or concatenating their string results. The authors evaluate these compositions on synthetic FlashFill++ tasks and compare DAPIP’s predictions with programs inferred by FlashFill on its benchmark.[^finding-9]
- The authors report that DAPIP failed to solve 55% of the FlashFill benchmarks. Its programs were capped at a length of 10, and the unsolved examples shown required longer programs.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 1704.04327v1. [Citing source 1](https://arxiv.org/pdf/2206.04615v3#page=56).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=2).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=6).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=6).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=7).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=9).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1704.04327v1#page=12).
