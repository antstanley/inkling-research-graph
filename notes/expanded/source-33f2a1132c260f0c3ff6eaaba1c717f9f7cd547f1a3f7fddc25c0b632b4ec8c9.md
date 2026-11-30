---
type: Research Paper
title: "MMAR: A Challenging Benchmark for Deep Reasoning in Speech, Audio, Music, and Their Mix"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2505.13032v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: a056e041ce9d6a1606ca9d5dc0ab8f970935f7d4487edd27a52b5f1fcb1a9d2a
reviewed_chunks: 8
extracted_characters: 74687
source_id: source-33f2a1132c260f0c3ff6eaaba1c717f9f7cd547f1a3f7fddc25c0b632b4ec8c9
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2505.13032v1#page=1
  - id: finding-2
    resource: https://arxiv.org/pdf/2505.13032v1#page=3
  - id: finding-3
    resource: https://arxiv.org/pdf/2505.13032v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2505.13032v1#page=4
  - id: finding-5
    resource: https://arxiv.org/pdf/2505.13032v1#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2505.13032v1#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2505.13032v1#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2505.13032v1#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2505.13032v1#page=13
  - id: finding-10
    resource: https://arxiv.org/pdf/2505.13032v1#page=13
  - id: finding-11
    resource: https://arxiv.org/pdf/2505.13032v1#page=16
  - id: finding-12
    resource: https://arxiv.org/pdf/2505.13032v1#page=17
  - id: finding-13
    resource: https://arxiv.org/pdf/2505.13032v1#page=20
  - id: finding-14
    resource: https://arxiv.org/pdf/2505.13032v1#page=20
  - id: finding-15
    resource: https://arxiv.org/pdf/2505.13032v1#page=21
  - id: finding-16
    resource: https://arxiv.org/pdf/2505.13032v1#page=22

---

# Findings

- The authors built MMAR from 1,000 audio, question, and answer triplets drawn from internet videos. Each item includes a reasoning rationale and belongs to one of four layers covering signal, perception, semantics, and culture. The benchmark spans sound, speech, music, and mixtures of these modalities.[^finding-1]
- The authors evaluated 30 models across five categories and found that no open-source model in the standard audio-language category significantly exceeded random guessing. Gemini 2.0 Flash led overall, and models with explicit reasoning performed better in the reported comparisons.[^finding-2]
- MMAR uses newly collected clips with naturally occurring mixtures. Its seven audio domains cover sound, music, and speech individually and in every combination. The authors report a mean clip duration of 19.94 seconds.[^finding-3]
- Experts wrote and reviewed questions that require multistep inference. Some tasks demand graduate-level perceptual skills and domain knowledge, and some require reasoning jointly across sound, speech, and music. The authors report 16 task subcategories across four reasoning layers.[^finding-4]
- Different people authored, corrected, and reviewed each question. Most questions had four choices, with a minority offering two or three. The authors scored models by the accuracy of their final choices.[^finding-5]
- The authors report an overall random-guess baseline of 29.32 percent, compared with 56.70 percent for the strongest open-source model and 65.60 percent for the overall leader. Music-related tasks were particularly difficult.[^finding-6]
- The authors report that all three representative models scored highest on semantic tasks and lowest on signal tasks. Replacing audio with noise lowered accuracy for all three, although the strongest of them still scored slightly above chance, suggesting that some textual cues remained.[^finding-7]
- The authors found that improving either the captioning model or the downstream reasoning model raised accuracy. In their review of 100 Audio-Reasoner failures, they attributed 37 percent to perception, 20 percent to reasoning, 9 percent to knowledge gaps, and 34 percent to other issues.[^finding-8]
- MMAR organizes tasks into four layers to evaluate reasoning depth, from direct acoustic analysis to cultural understanding.[^finding-9]
- Signal tasks assess features such as pitch, duration, and rhythm. Perception tasks assess whether models can interpret patterns such as sound types and musical instrumentation.[^finding-10]
- Semantic tasks ask models to infer meaning or intent from speech and sound events. Cultural tasks ask them to combine what they hear with social context, world knowledge, or domain expertise.[^finding-11]
- MMAR was designed around questions that depend on audio and require multiple reasoning cues. Annotators reviewed the question, choices, answer, reasoning, and metadata through a staged review process.[^finding-12]
- The authors report that all models in their comparison scored lower on MMAR than on the MMAU test-mini split. Qwen-2.5-Omni 7B fell from over 65% accuracy to below 60%.[^finding-13]
- The authors report that perception errors were the most frequent failure type at 37%, followed by reasoning errors at 20% and knowledge gaps at 9% among the categories analyzed in this chunk.[^finding-14]
- The authors attribute 34% of errors to other failure modes, including incorrect choice selection despite correct reasoning at 15%, generation collapse at 12%, choice formatting at 4%, and instruction misinterpretation at 3%.[^finding-15]
- The authors report average accuracy of 50.70% to 54.40% for caption-to-language-model pipelines and 23.30% to 36.30% in the separate tests that replaced audio with noise. They flag residual text bias and limited coverage in the 1,000-item benchmark.[^finding-16]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 8 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the paper, whose sole arXiv revision is 2505.13032v1. [Citing source 1](https://arxiv.org/pdf/2410.18908v6#page=30).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=3).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=4).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=13).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=13).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=16).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=17).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=20).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=20).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=21).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2505.13032v1#page=22).
