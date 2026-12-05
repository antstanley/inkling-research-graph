---
type: document
title: "context : remove logits_all flag by ggerganov · Pull Request #13284 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/13284
description: Findings from the retrieved public document.
source_sha256: 706c7a3e2a62c9b70353ba3d1f3697b0f1306170b587a6f54582fa24efed5d16
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The libllama API change removes the deprecated logits_all flag to simplify llama_context logic. Callers can use llama_batch::logits to retain the same behavior. [Primary source](https://github.com/ggml-org/llama.cpp/pull/13284)
- The change removes logits_all from llama_context_params and moves the boolean fields to the end of the struct. [Primary source](https://github.com/ggml-org/llama.cpp/pull/13284)
