---
type: document
title: "llama : remove Tail-Free sampling by ggerganov · Pull Request #10071 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/10071
description: Findings from the retrieved public document.
source_sha256: 15974c8a157d73f4266331af1f66ec4927d7627873155745175856285988073f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The source explains that greedy sampling selects the most likely token at each step and can produce a sequence with lower overall probability than another sequence. [Primary source](https://github.com/ggml-org/llama.cpp/pull/10071)
- A contributor reports that setting top_k to 0 and top_p to 1.0 improved their top benchmark scores across multiple models on a personal test covering coding, translation, math, and retrieval-augmented generation. [Primary source](https://github.com/ggml-org/llama.cpp/pull/10071)
