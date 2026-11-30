---
type: Research Paper
title: "PalmTree: Learning an Assembly Language Model for Instruction Embedding"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2103.03809v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: 740e9a67f972490bb9afbb1bfbe1de1a772dfd9de1dd86b37a294b277b81399f
reviewed_chunks: 9
extracted_characters: 82932
source_id: source-fd456c3b7d864fdb728dcbde2ea04544eef56a69ca043a1e10444ecee5a9c3b8
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2103.03809v3#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2103.03809v3#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2103.03809v3#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2103.03809v3#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2103.03809v3#page=4
  - id: finding-6
    resource: https://arxiv.org/pdf/2103.03809v3#page=4
  - id: finding-7
    resource: https://arxiv.org/pdf/2103.03809v3#page=7
  - id: finding-8
    resource: https://arxiv.org/pdf/2103.03809v3#page=7
  - id: finding-9
    resource: https://arxiv.org/pdf/2103.03809v3#page=8
  - id: finding-10
    resource: https://arxiv.org/pdf/2103.03809v3#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/2103.03809v3#page=10
  - id: finding-12
    resource: https://arxiv.org/pdf/2103.03809v3#page=10
  - id: finding-13
    resource: https://arxiv.org/pdf/2103.03809v3#page=12
  - id: finding-14
    resource: https://arxiv.org/pdf/2103.03809v3#page=12
  - id: finding-15
    resource: https://arxiv.org/pdf/2103.03809v3#page=13
  - id: finding-16
    resource: https://arxiv.org/pdf/2103.03809v3#page=15
  - id: finding-17
    resource: https://arxiv.org/pdf/2103.03809v3#page=15

---

# Findings

- PalmTree aims to learn general-purpose representations of assembly instructions through three self-supervised tasks on large collections of unlabeled binaries. The tasks capture instruction structure, control-flow context, and data dependencies.[^finding-1]
- The authors report that PalmTree led the intrinsic evaluations and outperformed the other instruction embedding methods on every downstream binary analysis task they tested.[^finding-2]
- The authors compare raw-byte encoding, manually designed features, and learned representations. Learned encodings aim to capture higher-level instruction semantics for downstream binary analysis.[^finding-3]
- The authors identify two challenges for instruction embeddings. Assembly instructions have diverse internal structures, and compiler optimizations can make nearby instructions a noisy signal of their relationships.[^finding-4]
- PalmTree uses a BERT-based model and breaks assembly instructions into fine-grained tokens. Predicting missing tokens helps the model learn the internal structure of instructions.[^finding-5]
- PalmTree learns relationships between instructions through two complementary objectives. One predicts co-occurrence in a control-flow window, and the other models data dependencies between instructions.[^finding-6]
- PalmTree represents each instruction by averaging the hidden states from the transformer's penultimate layer. Downstream applications can reuse frozen embeddings or fine-tune the model.[^finding-7]
- The authors report that PalmTree outperformed existing instruction embedding methods such as word2vec and Asm2Vec even with its pretrained parameters frozen.[^finding-8]
- The authors evaluated whether PalmTree embeddings distinguish assembly instructions by opcode and operand. They reported mean outlier detection accuracies of 87.1 percent for opcodes and 94.4 percent for operands.[^finding-9]
- The authors averaged instruction embeddings to represent basic blocks and used those representations to search for semantically equivalent blocks. They reported an AUC of 0.922 for PalmTree, the highest among the models evaluated.[^finding-10]
- The authors tested Gemini for binary code similarity using different software families and compilers for training and testing. They reported an AUC of 0.921 with PalmTree embeddings and 0.866 with Gemini’s original features.[^finding-11]
- The authors compared instruction embeddings in EKLAVYA, which infers the number and primitive types of function arguments. They reported test accuracy of 94.6 percent with PalmTree and 85.6 percent with word2vec.[^finding-12]
- The authors reported that PalmTree outperformed the other embedding approaches across their downstream evaluations. For memory region classification, they reported F1 scores of 0.855 for global memory and 0.714 for heap memory, compared with 0.835 and 0.584 for the original DeepVSA model.[^finding-13]
- The authors benchmarked encoding throughput at several embedding sizes. They reported that the default 128-dimensional PalmTree model encoded about 14,332 instructions per second and processed 107 binaries in about 70 seconds.[^finding-14]
- The authors pretrained PalmTree to represent assembly instructions using objectives based on masked tokens, instruction context, and definition and use relationships. They reported that it achieved the best performance among the models they compared in both intrinsic tests and downstream evaluations.[^finding-15]
- The PalmTree authors compared four embedding sizes on opcode outlier detection, operand outlier detection, and basic block similarity search. The largest embedding led both outlier detection metrics and tied the next-largest embedding for the highest similarity search AUC.[^finding-16]
- The authors evaluated PalmTree embeddings on function type signature inference using EKLAVYA. Across the four context window settings they tested, the authors reported a highest mean accuracy of 94.5 percent.[^finding-17]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2103.03809v3 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=189).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=4).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=4).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=7).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=7).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=8).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=10).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=10).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=12).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=12).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=13).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=15).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2103.03809v3#page=15).
