---
type: document
title: "Training with unsloth · Issue #919 · FlagOpen/FlagEmbedding · GitHub"
resource: https://github.com/FlagOpen/FlagEmbedding/issues/919
description: Findings from the retrieved public document.
source_sha256: b63ed4d4c5c0382b3e9264f0c7ff6d2707c69b7ab40f206b734592ec44659cbc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The authors chose Unsloth to fine-tune Llama-3 because they found it could handle the model’s large vocabulary efficiently. [Primary source](https://github.com/FlagOpen/FlagEmbedding/issues/919)
- The authors propose splitting loss computation for long sequences and implementing a custom backward pass to avoid allocating the full sequence-by-vocabulary table in GPU memory. [Primary source](https://github.com/FlagOpen/FlagEmbedding/issues/919)
