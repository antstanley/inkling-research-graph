---
type: document
title: "Multi-Node Inference — AIBrix"
resource: https://aibrix.readthedocs.io/latest/features/model-serving/multi-node-inference.html
description: Findings from the retrieved public document.
source_sha256: 852a946f504a91ec9ac241bb3f03c0e1cf00d12f1b68908a0d21469889fc51e4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Distributed inference spreads a language model across nodes or devices so it can run when it exceeds a single machine’s memory capacity. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/multi-node-inference.html)
- The AIBrix gateway sends inference requests only to Ray head pods. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/multi-node-inference.html)

## Extracted text segment 2

- StormService groups synchronized pods within each replica so the inference engine can use tensor parallelism across nodes. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/multi-node-inference.html)
- The guide states that official vLLM container images include the packages needed for distributed inference starting with version 0.6.6. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/multi-node-inference.html)
