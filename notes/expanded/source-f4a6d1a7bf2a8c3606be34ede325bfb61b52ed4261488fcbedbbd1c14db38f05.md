---
type: Research Paper
title: "DiLu: A Knowledge-Driven Approach to Autonomous Driving with Large Language Models"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2309.16292v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: e02224c5c0c94e40b0bed9a0c8a00acd053b867151110e89bbed25b529592f8b
reviewed_chunks: 8
extracted_characters: 72393
source_id: source-f4a6d1a7bf2a8c3606be34ede325bfb61b52ed4261488fcbedbbd1c14db38f05
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2309.16292v3#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2309.16292v3#page=4
  - id: finding-3
    resource: https://arxiv.org/pdf/2309.16292v3#page=7
  - id: finding-4
    resource: https://arxiv.org/pdf/2309.16292v3#page=7
  - id: finding-5
    resource: https://arxiv.org/pdf/2309.16292v3#page=8
  - id: finding-6
    resource: https://arxiv.org/pdf/2309.16292v3#page=9
  - id: finding-7
    resource: https://arxiv.org/pdf/2309.16292v3#page=13
  - id: finding-8
    resource: https://arxiv.org/pdf/2309.16292v3#page=13
  - id: finding-9
    resource: https://arxiv.org/pdf/2309.16292v3#page=14
  - id: finding-10
    resource: https://arxiv.org/pdf/2309.16292v3#page=16
  - id: finding-11
    resource: https://arxiv.org/pdf/2309.16292v3#page=16
  - id: finding-12
    resource: https://arxiv.org/pdf/2309.16292v3#page=19
  - id: finding-13
    resource: https://arxiv.org/pdf/2309.16292v3#page=19

---

# Findings

- The authors evaluated DiLu in a closed-loop driving environment. They report that DiLu performed comparably to a reinforcement learning baseline using 40 stored experiences, while the baseline trained for 600,000 episodes.[^finding-1]
- DiLu uses similar past driving experiences to inform current decisions. A separate reflection module reviews completed decision sequences for safety and stores revisions for future use.[^finding-2]
- The authors used Highway-env to vary traffic density and lane count in simulation. They measured progress in consecutive collision-free decision frames and counted 30 frames as a completed task.[^finding-3]
- The authors report that with 40 stored experiences, DiLu completed almost all tests when given five examples per decision. With three examples the median was 27 collision-free steps, and with one example it was 25.[^finding-4]
- The authors report that both systems lost performance when moved to a busier simulated highway with more lanes. In the most congested setting, DiLu completed 35 percent of trials and GRAD completed 10 percent.[^finding-5]
- The authors report that memories drawn from real-world trajectories transferred better to more congested simulated traffic than memories drawn from simulation. They also report decision latency of 5 to 10 seconds and identify model hallucinations as a remaining limitation.[^finding-6]
- The authors used a simulated four-lane motorway as their default setting and defined success as driving for 30 seconds at a reasonable speed without a collision.[^finding-7]
- The driving agent received each vehicle's current position, speed, and acceleration. It had to assess traffic interactions without direct access to other vehicles' intentions or explicit risk information.[^finding-8]
- The authors show that the memory module can retrieve examples of similar driving situations even when those examples recommend different actions. The agent still has to judge which action fits the current situation.[^finding-9]
- The reflection module reviews a simulated driving error, proposes a corrected decision, and records what could prevent a similar mistake in a future scenario.[^finding-10]
- The authors' third case illustrates how an explicit route goal can change the agent's choice among maneuvers it considers feasible.[^finding-11]
- The authors report that the reflection module identified an overlooked gap between vehicles after a simulated collision and considered the time available for the maneuver when revising its decision.[^finding-12]
- The authors averaged training rewards over five independent runs and used standard deviations to show how much the rewards varied across runs.[^finding-13]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 8 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2309.16292v3 as a representative of the cited work. [Citing source 1](https://arxiv.org/html/2404.13501v1#bib.bib168) [Citing source 2](https://arxiv.org/pdf/2404.13501v1#page=38).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=2).
[^finding-2]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=4).
[^finding-3]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=7).
[^finding-4]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=7).
[^finding-5]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=8).
[^finding-6]: [Chunk 4 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=9).
[^finding-7]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=13).
[^finding-8]: [Chunk 5 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=13).
[^finding-9]: [Chunk 6 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=14).
[^finding-10]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=16).
[^finding-11]: [Chunk 7 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=16).
[^finding-12]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=19).
[^finding-13]: [Chunk 8 supporting passage](https://arxiv.org/pdf/2309.16292v3#page=19).
