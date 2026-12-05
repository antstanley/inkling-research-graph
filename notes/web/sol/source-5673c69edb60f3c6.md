---
type: document
title: "Misc. bug: --cache-reuse no longer seems to be caching prompt prefixes · Issue #15082 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/issues/15082
description: Findings from the retrieved public document.
source_sha256: 50b2e2f79fef0fe46966e1134517b44087471f1fcf471cc9d6633ad35e66a242
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The reporter observed that affected llama.cpp builds processed follow-up prompts from byte zero even when the first roughly 1,000 characters matched. [Primary source](https://github.com/ggml-org/llama.cpp/issues/15082)
- The discussion explains that cache reuse for iSWA models requires --swa-full because reuse depends on retaining the full key-value cache. [Primary source](https://github.com/ggml-org/llama.cpp/issues/15082)
