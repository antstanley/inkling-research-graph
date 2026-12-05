---
type: document
title: "inkling-ikv/benchmarks/undo_ab_control/REPORT.md at ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae · Eriskii/inkling-ikv · GitHub"
resource: https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_control/REPORT.md
description: Findings from the retrieved public document.
source_sha256: 60b3e9c78002e990b3a60ecf4f28cf825888e9440959ab7ac44b85303626c5a9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The audit used a matched raw-prefill control for the Rust edit-history benchmark, disabling .ikv cartridge stitching while keeping the backend, sampling, sandbox, prompt, and baseline fixed. [Primary source](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_control/REPORT.md)
- The audit reports that raw prefill took 96.13 seconds across three shared file reads, while cartridge stitching plus the subsequent time to first token totaled 1.60 seconds. [Primary source](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_control/REPORT.md)

## Extracted text segment 2

- The source reports that six raw source reads accounted for 93.8% of the run’s total time to first token. [Primary source](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_control/REPORT.md)
- The source reports that the diff algorithm produced optimal edit scripts in 10 deterministic cases and 250 randomized tests, with a limit of 400 lines per side. [Primary source](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_control/REPORT.md)
