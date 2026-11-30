---
type: Research Paper
title: "Snips Voice Platform: an embedded Spoken Language Understanding system for private-by-design voice interfaces"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/1805.10190v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: b57f4a8f03adb017ee62e655b4dd84dd77675f7bb58a3291231e83c763a6f5f1
reviewed_chunks: 9
extracted_characters: 84455
source_id: source-f4fb8c6bd802c74d7d5f37b65934dfd67e5eba2ada4dcb963adbf6a5e51cf762
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/1805.10190v3#page=3
  - id: finding-2
    resource: https://arxiv.org/pdf/1805.10190v3#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/1805.10190v3#page=6
  - id: finding-4
    resource: https://arxiv.org/pdf/1805.10190v3#page=6
  - id: finding-5
    resource: https://arxiv.org/pdf/1805.10190v3#page=7
  - id: finding-6
    resource: https://arxiv.org/pdf/1805.10190v3#page=10
  - id: finding-7
    resource: https://arxiv.org/pdf/1805.10190v3#page=11
  - id: finding-8
    resource: https://arxiv.org/pdf/1805.10190v3#page=11
  - id: finding-9
    resource: https://arxiv.org/pdf/1805.10190v3#page=14
  - id: finding-10
    resource: https://arxiv.org/pdf/1805.10190v3#page=14
  - id: finding-11
    resource: https://arxiv.org/pdf/1805.10190v3#page=17
  - id: finding-12
    resource: https://arxiv.org/pdf/1805.10190v3#page=18
  - id: finding-13
    resource: https://arxiv.org/pdf/1805.10190v3#page=21
  - id: finding-14
    resource: https://arxiv.org/pdf/1805.10190v3#page=22
  - id: finding-15
    resource: https://arxiv.org/pdf/1805.10190v3#page=24
  - id: finding-16
    resource: https://arxiv.org/pdf/1805.10190v3#page=27
  - id: finding-17
    resource: https://arxiv.org/pdf/1805.10190v3#page=29

---

# Findings

- The authors describe a voice platform that trains models on servers and runs speech recognition and language understanding locally after deployment. They say the platform neither collects nor stores personal user data.[^finding-1]
- The authors use public or commercial speech data to train the acoustic model and simulate noise and reverberation so training can reflect difficult listening conditions without collecting users’ speech.[^finding-2]
- On LibriSpeech, the authors report that augmenting 460 hours of clean training data reduced word error rate from 23.1 percent to 19.7 percent on the more challenging test split. On the clean test split, the rate changed from 6.6 percent to 6.5 percent.[^finding-3]
- The authors report that the selected acoustic model occupied 10 MB on disk and ran six to ten times faster than the 59 MB model. The smaller model ran faster than real time on the Raspberry Pi 3.[^finding-4]
- The authors evaluate spoken language understanding by whether the system correctly identifies the intent and extracts the relevant slot values from speech.[^finding-5]
- The authors report that the dynamic language model preserved decoding accuracy, reduced model size on disk, and supported real-time decoding on the Raspberry Pi 3.[^finding-6]
- The authors describe on-device personalization that lets the assistant recognize vocabulary specific to the user while keeping sensitive data on the device.[^finding-7]
- Snips uses recognition confidence to flag uncertain words so the language understanding system can infer the request and extract relevant details from the words it recognized reliably.[^finding-8]
- The authors evaluate Snips language understanding on a published benchmark and an open in-house dataset. The published benchmark combines intent classification and slot filling in an average F1 score.[^finding-9]
- The authors report that Snips ranked second overall across three benchmark corpora, with an aggregate F1 score of 0.877.[^finding-10]
- The authors evaluated how well the SmartLights and Weather assistants identified intents and extracted details from crowdsourced speech, reporting precision, recall, and F1 scores.[^finding-11]
- The authors trained assistant-specific language models using crowdsourced examples, without collecting queries from people using the assistants.[^finding-12]
- The authors report that increasing the training set from 10 to 500 queries per intent improved slot-filling F1 by an average of 32 percentage points.[^finding-13]
- The authors describe an offline voice platform that processes queries on small devices and keeps them off cloud services.[^finding-14]
- In the in-house benchmark, the authors report that Snips slot-filling F1 rose from 0.577 to 0.823 for music requests and from 0.742 to 0.943 for weather requests when the training set grew from 70 to 2,000 queries per intent.[^finding-15]
- The bibliography cites privacy-by-design principles for ubiquitous computing and research on simulated speech for far-field recognition.[^finding-16]
- The bibliography cites research on minimizing word errors and calibrating recognition confidence, two topics relevant to aggregate speech recognition evaluation.[^finding-17]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 9 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 1805.10190v3 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2206.04615v3#page=60) [Citing source 2](https://arxiv.org/pdf/2410.18908v6#page=26).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=3).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=4).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=6).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=6).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=7).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=10).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=11).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=11).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=14).
[^finding-10]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=14).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=17).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=18).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=21).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=22).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=24).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=27).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/1805.10190v3#page=29).
