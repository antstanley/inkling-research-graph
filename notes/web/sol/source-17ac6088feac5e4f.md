---
type: document
title: "server : preserve context checkpoints across slot save/restore by Tough-Respawn · Pull Request #26004 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/26004
description: Findings from the retrieved public document.
source_sha256: b8acb4164593ef4b3cd779c644efde399332b03ea693f3687d9df4c3c4fd2ebd
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The change appends context checkpoints to the slot save file so restored SWA and hybrid or recurrent models can reuse cached prompt prefixes. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26004)
- In a Vulkan benchmark, the tester reported that the first request after restoring a slot took 4.7 seconds with the fix, down from 181.9 seconds on master. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26004)

## Extracted text segment 2

- In a single cross-machine restore test, the tester reported that Metal produced the same completion hash as CUDA after restoring the CUDA slot. The Metal control run produced a different hash. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26004)
- The patch author reported that save and restore responses now include checkpoint bytes in their totals, and tests compare both reported counts with the actual file size. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26004)

## Extracted text segment 3

- The fix targets named session state saved through /slots so it can be restored after a server restart. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26004)
- In a production test with a roughly 4,500-token prefix, the tester reported that the fix enabled reuse of all restored tokens and reduced wall-clock time from about 71 seconds to 3 seconds. [Primary source](https://github.com/ggml-org/llama.cpp/pull/26004)
