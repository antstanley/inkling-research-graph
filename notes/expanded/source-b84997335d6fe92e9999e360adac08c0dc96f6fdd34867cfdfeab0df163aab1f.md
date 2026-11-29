---
type: Research Paper
title: "AutoWebGLM: Bootstrap And Reinforce A Large Language Model-based Web Navigating Agent"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2404.03648v1
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: ef0fe7071f4c24a6284edaa0e3aefd802c75ffe6d9ae48dad429889b1e771238
reviewed_chunks: 8
extracted_characters: 68348
source_id: source-b84997335d6fe92e9999e360adac08c0dc96f6fdd34867cfdfeab0df163aab1f
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2404.03648v1#page=3
  - id: finding-2
    resource: https://arxiv.org/pdf/2404.03648v1#page=1
  - id: finding-3
    resource: https://arxiv.org/pdf/2404.03648v1#page=4
  - id: finding-4
    resource: https://arxiv.org/pdf/2404.03648v1#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/2404.03648v1#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/2404.03648v1#page=9
  - id: finding-7
    resource: https://arxiv.org/pdf/2404.03648v1#page=10
  - id: finding-8
    resource: https://arxiv.org/pdf/2404.03648v1#page=11
  - id: finding-9
    resource: https://arxiv.org/pdf/2404.03648v1#page=12
  - id: finding-10
    resource: https://arxiv.org/pdf/2404.03648v1#page=12
  - id: finding-11
    resource: https://arxiv.org/pdf/2404.03648v1#page=16
  - id: finding-12
    resource: https://arxiv.org/pdf/2404.03648v1#page=15
  - id: finding-13
    resource: https://arxiv.org/pdf/2404.03648v1#page=20
  - id: finding-14
    resource: https://arxiv.org/pdf/2404.03648v1#page=24
  - id: finding-15
    resource: https://arxiv.org/pdf/2404.03648v1#page=25
  - id: finding-16
    resource: https://arxiv.org/pdf/2404.03648v1#page=24

---

# Findings

- AutoWebGLM uses ChatGLM3-6B to make browsing decisions. Its browser framework simplifies HTML and uses optical character recognition to capture text from screenshots.[^finding-1]
- The authors introduce AutoWebBench to evaluate browser navigation in English and Chinese. They report that a substantial gap remains between AutoWebGLM and human performance on challenging tasks.[^finding-2]
- The agent observes the task description, simplified HTML, its position on the page, and its previous actions. These inputs provide structural, spatial, and historical context.[^finding-3]
- The authors used a hybrid human and AI approach to build training data, covering webpage recognition and single-step interactions before moving to complex tasks.[^finding-4]
- The authors evaluated AutoWebBench on 50 human-verified traces per split, using familiar websites for the in-domain split and websites held out of training for the out-of-domain split.[^finding-5]
- The authors report that AutoWebGLM achieved English cross-task and cross-domain step success rates of 64.8 and 58.6 percent. The corresponding Chinese rates were 65.4 and 61.8 percent.[^finding-6]
- The authors report that AutoWebGLM averaged 59.5 percent step success on Mind2Web and achieved scores of 89.3 percent on MiniWoB++ and 18.2 percent on WebArena after benchmark-specific fine-tuning.[^finding-7]
- The authors attribute 44 percent of observed errors to hallucinations, 28 percent to poor graphical recognition, 20 percent to misinterpretation of task context, and 8 percent to pop-up interruptions.[^finding-8]
- AUTOWEBGLM is a language model agent that limits the amount of HTML text it processes. The authors use curriculum learning, reinforcement learning, and rejection sampling fine-tuning to improve webpage comprehension and browser operation.[^finding-9]
- The authors introduce a bilingual benchmark for evaluating web browsing agents.[^finding-10]
- Across 56 controlled MiniWoB++ tasks, the authors report an average success rate of 89.3 percent for AUTOWEBGLM. HTML-T5-XL scored 85.6 percent, WebN-T5-XL 48.4 percent, GPT-4 32.1 percent, and GPT-3.5-Turbo 13.4 percent.[^finding-11]
- The authors report using approximately 66,000 successful MiniWoB++ samples and 2,000 successful WebArena samples for rejection sampling fine-tuning.[^finding-12]
- The authors evaluated proposed annotation tasks for clarity, how typical they were for site users, and whether they could be completed.[^finding-13]
- The authors describe a shopping demonstration that ended before the intended product was selected because an unexpected pop-up interrupted the interaction.[^finding-14]
- The authors describe a task where the agent returned a general overview of renewable energy when asked to summarize a specific recent breakthrough.[^finding-15]
- The authors describe an answer generated without consulting a webpage and a map answer that gave too little geographic detail.[^finding-16]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 8 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.

ChatGLM v2 reference 18 uses the Bootstrap and Reinforce title from v1. V2 drops that wording and keeps the author list. [Pinned arXiv record](https://arxiv.org/abs/2404.03648v1) · [Citing bibliography](https://arxiv.org/pdf/2406.12793v2#page=14)

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=3).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=1).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=4).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=7).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=9).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=10).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=11).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=12).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=12).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=16).
[^finding-12]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=15).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=20).
[^finding-14]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=24).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=25).
[^finding-16]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2404.03648v1#page=24).
