---
type: document
title: "Flash-Decoding for long-context inference - PyTorch"
resource: https://pytorch.org/blog/flash-decoding/
description: Findings from the retrieved public document.
source_sha256: 7e7c996d6e66b89bd52d2dd1b850f3c91f26fc919229dd2222ff4da34b0fbd13
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Flash-Decoding computes attention over chunks of the key and value sequences in parallel, then uses log-sum-exp to scale each chunk's contribution to the combined output. [Primary source](https://pytorch.org/blog/flash-decoding/)
- The source reports up to an 8x decoding speedup for very long sequences in its CodeLlama 34B benchmark. [Primary source](https://pytorch.org/blog/flash-decoding/)
