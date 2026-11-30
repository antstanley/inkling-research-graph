---
type: Research Paper
title: "Audio Flamingo 3: Advancing Audio Intelligence with Fully Open Large Audio Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2507.08128v2
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: f966955628f247ed76c7207b7b86048a1790794cc3b5cea47287ec14417f3508
reviewed_chunks: 25
extracted_characters: 229761
source_id: source-53fe96ed870c84fddec8dd63a15b7b23befd16e1b73754168e4b9ecf47fce6e7
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2507.08128v2#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2507.08128v2#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2507.08128v2#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2507.08128v2#page=5
  - id: finding-5
    resource: https://arxiv.org/pdf/2507.08128v2#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2507.08128v2#page=6
  - id: finding-7
    resource: https://arxiv.org/pdf/2507.08128v2#page=8
  - id: finding-8
    resource: https://arxiv.org/pdf/2507.08128v2#page=9
  - id: finding-9
    resource: https://arxiv.org/pdf/2507.08128v2#page=10
  - id: finding-10
    resource: https://arxiv.org/pdf/2507.08128v2#page=9
  - id: finding-11
    resource: https://arxiv.org/pdf/2507.08128v2#page=12
  - id: finding-12
    resource: https://arxiv.org/pdf/2507.08128v2#page=17
  - id: finding-13
    resource: https://arxiv.org/pdf/2507.08128v2#page=16
  - id: finding-14
    resource: https://arxiv.org/pdf/2507.08128v2#page=19
  - id: finding-15
    resource: https://arxiv.org/pdf/2507.08128v2#page=20
  - id: finding-16
    resource: https://arxiv.org/pdf/2507.08128v2#page=21
  - id: finding-17
    resource: https://arxiv.org/pdf/2507.08128v2#page=23
  - id: finding-18
    resource: https://arxiv.org/pdf/2507.08128v2#page=23
  - id: finding-19
    resource: https://arxiv.org/pdf/2507.08128v2#page=24
  - id: finding-20
    resource: https://arxiv.org/pdf/2507.08128v2#page=26
  - id: finding-21
    resource: https://arxiv.org/pdf/2507.08128v2#page=27
  - id: finding-22
    resource: https://arxiv.org/pdf/2507.08128v2#page=29
  - id: finding-23
    resource: https://arxiv.org/pdf/2507.08128v2#page=31
  - id: finding-24
    resource: https://arxiv.org/pdf/2507.08128v2#page=34
  - id: finding-25
    resource: https://arxiv.org/pdf/2507.08128v2#page=32
  - id: finding-26
    resource: https://arxiv.org/pdf/2507.08128v2#page=35
  - id: finding-27
    resource: https://arxiv.org/pdf/2507.08128v2#page=36
  - id: finding-28
    resource: https://arxiv.org/pdf/2507.08128v2#page=37
  - id: finding-29
    resource: https://arxiv.org/pdf/2507.08128v2#page=38
  - id: finding-30
    resource: https://arxiv.org/pdf/2507.08128v2#page=40
  - id: finding-31
    resource: https://arxiv.org/pdf/2507.08128v2#page=42
  - id: finding-32
    resource: https://arxiv.org/pdf/2507.08128v2#page=43
  - id: finding-33
    resource: https://arxiv.org/pdf/2507.08128v2#page=45
  - id: finding-34
    resource: https://arxiv.org/pdf/2507.08128v2#page=46
  - id: finding-35
    resource: https://arxiv.org/pdf/2507.08128v2#page=47
  - id: finding-36
    resource: https://arxiv.org/pdf/2507.08128v2#page=49
  - id: finding-37
    resource: https://arxiv.org/pdf/2507.08128v2#page=48
  - id: finding-38
    resource: https://arxiv.org/pdf/2507.08128v2#page=51
  - id: finding-39
    resource: https://arxiv.org/pdf/2507.08128v2#page=52
  - id: finding-40
    resource: https://arxiv.org/pdf/2507.08128v2#page=52
  - id: finding-41
    resource: https://arxiv.org/pdf/2507.08128v2#page=54
  - id: finding-42
    resource: https://arxiv.org/pdf/2507.08128v2#page=54
  - id: finding-43
    resource: https://arxiv.org/pdf/2507.08128v2#page=56
  - id: finding-44
    resource: https://arxiv.org/pdf/2507.08128v2#page=56
  - id: finding-45
    resource: https://arxiv.org/pdf/2507.08128v2#page=57
  - id: finding-46
    resource: https://arxiv.org/pdf/2507.08128v2#page=58
  - id: finding-47
    resource: https://arxiv.org/pdf/2507.08128v2#page=61
  - id: finding-48
    resource: https://arxiv.org/pdf/2507.08128v2#page=61
  - id: finding-49
    resource: https://arxiv.org/pdf/2507.08128v2#page=61

---

# Findings

- Audio Flamingo 3 uses a shared encoder for speech, environmental sounds, and music. Its five-stage training curriculum gradually increases context length and task complexity to support reasoning over recordings up to 10 minutes long.[^finding-1]
- The authors report state-of-the-art results on more than 20 audio understanding and reasoning benchmarks after training with open-source audio data.[^finding-2]
- The authors train AF-Whisper on audio captioning so that one encoder can represent speech, sounds, and music. An audio adaptor maps those representations into the language model’s text embedding space.[^finding-3]
- To teach reasoning beyond basic recognition, the authors expanded AudioSkills with 4.5 million questions and answers, bringing AudioSkills-XL to 8 million pairs. The additions broadened coverage of music, environmental sounds, and speech in acoustic scenes.[^finding-4]
- The authors report adding more than one million reasoning questions and answers about speech recordings lasting 30 seconds to 10 minutes. LongAudio-XL covers skills such as summarization, information extraction, and tracking how topics develop over time.[^finding-5]
- The authors report that AF-Chat contains 75,000 dialogues for training models to reason about multiple audio clips across turns. Each dialogue averages 4.6 clips and 6.2 turns.[^finding-6]
- The authors report average accuracy of 72.42 percent for Audio Flamingo 3 on the MMAU test and 73.16 percent with on-demand reasoning. The reported prior best was 71.00 percent.[^finding-7]
- On the LongAudioBench extension with 2,500 human-annotated long-speech questions, the authors report a score of 72.9 for Audio Flamingo 3 and 66.2 for Gemini 2.5 Pro.[^finding-8]
- Audio Flamingo 3 uses a unified encoder for speech, music, and sound. The authors report scores of 72.42 on MMAU and 91.1 on ClothoAQA. Under the same reduced training data budget, the unified encoder improved speech recognition compared with the dual-encoder setup.[^finding-9]
- The authors report that AF3-Chat improved multi-turn audio chat performance by 30 percent relative to Qwen2.5-Omni on AF-Chat-test.[^finding-10]
- Karlgren and colleagues report a corpus of 100,000 podcasts that treats spoken English recordings as documents for research.[^finding-11]
- The cited MMAU and MMSU benchmarks evaluate multiple aspects of audio and spoken language understanding and reasoning.[^finding-12]
- The cited speech recognition research includes LibriSpeech, a corpus based on public-domain audiobooks, and a separate study that uses large-scale weak supervision.[^finding-13]
- The authors report 13,246,961 audio-text pairs for AF-Whisper training. The dataset combines speech, music, and environmental audio and incorporates existing transcripts or captions when available.[^finding-14]
- AudioSkills-XL organizes training questions by reasoning skill. The authors report one million music reasoning questions and roughly 1.74 million questions about speech in recordings that also contain other sounds.[^finding-15]
- AudioSkills-XL includes speech questions that require models to combine spoken content with ambient sounds or music to interpret scenes and infer what is happening.[^finding-16]
- The authors added yes-or-no questions about audible events after observing that models struggled to give negative answers.[^finding-17]
- The authors report that AF-Think contains 100,000 speech examples, 50,000 sound-only examples, and 100,000 music examples. Most speech questions require reasoning about both spoken content and ambient sounds.[^finding-18]
- The authors report that four audio researchers rated AF-Chat responses for factuality, usefulness, and depth on a five-point scale. The reported scores were averaged across test instances.[^finding-19]
- AF-Chat grouped similar and contrasting audio clips to build multi-turn dialogues. The authors report that AF3-Chat trained on these dialogues gave more relevant and in-depth responses than the version trained on dialogues built from randomly selected clips.[^finding-20]
- AF3 uses a streaming text-to-speech module and a neural audio codec to generate spoken output with low latency.[^finding-21]
- The authors report training their speech generation models on approximately 100,000 hours of audio drawn from public corpora and proprietary datasets.[^finding-22]
- LongAudio-XL supports research on how listeners connect ideas across extended speech. The authors report instance counts and audio durations by task and source dataset, including topic relationships, sarcasm identification, and summarization.[^finding-23]
- LongAudioXL uses transcript-based questions to train audio models to retrieve specific details and identify the main topic of extended speech.[^finding-24]
- The authors report one million LongAudioXL training pairs and break down instance counts and audio durations by dataset and question type.[^finding-25]
- LongAudioXL includes questions that ask models to identify a speech's main topic, reconstruct the order of topics, locate topics within the speech, and recognize changes in tone.[^finding-26]
- The authors use causal questions to train models to infer why a speaker made a statement by reasoning from the surrounding speech.[^finding-27]
- LongAudioXL's summarization tasks ask models to distill an entire speech or a selected portion, capturing its main points, decisions, or action items.[^finding-28]
- The authors use emotion-annotated dialogue to develop questions about what prompted a speaker's emotion or caused it to change.[^finding-29]
- LongAudioXL uses conversational context and emotion annotations to develop questions about sarcasm and a speaker's emotional state during an utterance.[^finding-30]
- The authors develop questions about how speakers respond to one another in dialogue. They also describe a separate short-audio task that uses captions and transcripts to develop questions about sounds in context.[^finding-31]
- The authors describe an AudioSkills-XL task that asks models to interpret speech in the context of surrounding sounds.[^finding-32]
- The authors combine song metadata with model-generated captions to create music descriptions and question-answer pairs for training audio understanding models.[^finding-33]
- The authors use the Million Songs Dataset to develop music reasoning questions about genre, mood, temporal relationships, and cultural context.[^finding-34]
- The authors use Music4All metadata such as genre, tempo, and energy alongside model-generated captions to develop training descriptions and music knowledge questions.[^finding-35]
- The authors develop open-ended reasoning questions for Music4All that ask models to connect audible cues to musical structure, instrument interaction, and expressive changes.[^finding-36]
- The authors use descriptive tags, musical metadata, and generated captions to develop Music4All questions about properties such as rhythm, melody, harmony, and texture.[^finding-37]
- The authors use AudioSet-SL event annotations to generate yes-or-no questions about whether particular sounds are audible.[^finding-38]
- The authors group clips by semantic and event similarity to generate multi-turn training dialogues that ask audio models to compare clips and answer follow-up questions.[^finding-39]
- The authors describe generating multi-turn dialogues about speech, sounds, and music to train AF-Chat to interpret audio, compare clips, and answer follow-up questions.[^finding-40]
- The authors describe enriching selected AF-Think answers with brief explanations grounded in speech and ambient sounds while retaining direct answers for simpler questions.[^finding-41]
- The authors describe using speech questions from LongAudio-XL and music questions from AudioSkills-XL to develop AF-Think answers with brief audio-grounded explanations.[^finding-42]
- The authors describe creating multiple-choice questions that test reasoning across spoken content and environmental sounds, with captions and transcripts available as optional context during question development.[^finding-43]
- The authors describe using Speech-in-Sound Caps to develop multiple-choice AF-Think questions that require interpreting speech and ambient sounds together.[^finding-44]
- The authors describe using paired music captions to develop AudioSkills-XL questions on texture, melody, rhythm, and tempo, with difficulty labels for evaluating audio language models.[^finding-45]
- The authors describe AudioSkills-XL questions that assess reasoning about musical harmony and chords.[^finding-46]
- The authors describe using audio captions to develop multiple-choice questions about environmental conditions, sound event recognition, and causal relationships among audible events.[^finding-47]
- The authors designed AudioSkills-XL questions to assess whether models can reason about identifiable events in audio clips.[^finding-48]
- The authors combined transcripts, speech characteristics, and ambient sound descriptions into captions used for pretraining and to generate additional questions and answers.[^finding-49]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 25 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2507.08128v2 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2410.18908v6#page=28).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=5).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=6).
[^finding-7]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=8).
[^finding-8]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=9).
[^finding-9]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=10).
[^finding-10]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=9).
[^finding-11]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=12).
[^finding-12]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=17).
[^finding-13]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=16).
[^finding-14]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=19).
[^finding-15]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=20).
[^finding-16]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=21).
[^finding-17]: [Chunk 9 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=23).
[^finding-18]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=23).
[^finding-19]: [Chunk 10 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=24).
[^finding-20]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=26).
[^finding-21]: [Chunk 11 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=27).
[^finding-22]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=29).
[^finding-23]: [Chunk 12 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=31).
[^finding-24]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=34).
[^finding-25]: [Chunk 13 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=32).
[^finding-26]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=35).
[^finding-27]: [Chunk 14 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=36).
[^finding-28]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=37).
[^finding-29]: [Chunk 15 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=38).
[^finding-30]: [Chunk 16 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=40).
[^finding-31]: [Chunk 16 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=42).
[^finding-32]: [Chunk 17 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=43).
[^finding-33]: [Chunk 17 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=45).
[^finding-34]: [Chunk 18 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=46).
[^finding-35]: [Chunk 18 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=47).
[^finding-36]: [Chunk 19 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=49).
[^finding-37]: [Chunk 19 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=48).
[^finding-38]: [Chunk 20 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=51).
[^finding-39]: [Chunk 20 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=52).
[^finding-40]: [Chunk 21 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=52).
[^finding-41]: [Chunk 21 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=54).
[^finding-42]: [Chunk 22 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=54).
[^finding-43]: [Chunk 22 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=56).
[^finding-44]: [Chunk 23 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=56).
[^finding-45]: [Chunk 23 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=57).
[^finding-46]: [Chunk 24 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=58).
[^finding-47]: [Chunk 24 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=61).
[^finding-48]: [Chunk 25 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=61).
[^finding-49]: [Chunk 25 supporting passage](https://arxiv.org/pdf/2507.08128v2#page=61).
