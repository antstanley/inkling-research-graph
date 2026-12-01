---
type: document
title: "inkling-ikv/benchmarks/undo_ab_sparse/REPORT.md at ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae · Eriskii/inkling-ikv · GitHub"
resource: https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_sparse/REPORT.md
description: Findings from the retrieved public document.
source_sha256: 355ff409001c3d55ba4e7571c48c5f9150b6c44735d7921d090468a29b286ca3
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The audit documents the 256K sparse backend run for comparison with an archived 128K dense FP16 run. [Primary source](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_sparse/REPORT.md)
- The audit found that the diff renderer could show unchanged lines as both removed and added when comparing versions of a modified file. [Primary source](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_sparse/REPORT.md)

## Extracted text segment 2

- The review found that the diff renderer could display an unchanged line as both a deletion and an addition because its traceback used misaligned table indices. [Primary source](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_sparse/REPORT.md)
- The review found that undo restores prior file contents by truncating and rewriting the original file in place, leaving the restore non-atomic. [Primary source](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/benchmarks/undo_ab_sparse/REPORT.md)
