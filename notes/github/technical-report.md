---
type: document
title: erisinky technical report
resource: https://github.com/Eriskii/erisinky/blob/4be5bed685e937e4cb6f0143bb17afa5cb51a763/docs/technical_report.html
description: Engine author's experiment log and comparison of dense, quantized and sparse KV cache modes.
---

The report follows experiments on rotating and quantizing KV states, SSD offload of model experts, page selection, multi-session sharing and precomputed file ingestion. The reported drop from roughly 8.16 GiB to 109 MiB concerns an author's 256K-token cache working-set configuration. Disk retention, model weight memory and hardware are separate qualifications on that figure. The report also records negative results, including a small-tile MoE variant that lost to the four-class configuration. [Pinned technical report](https://github.com/Eriskii/erisinky/blob/4be5bed685e937e4cb6f0143bb17afa5cb51a763/docs/technical_report.html)

The local 25-task scorecard combines code questions and synthetic tests. Its sparse result varies with reasoning settings, and the benchmark sample limits how far the result generalizes. See the companion notes and the original benchmark for the task mix. [Companion research notes](research-notes.md) [RULER](https://arxiv.org/abs/2404.06654)
