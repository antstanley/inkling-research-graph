---
type: document
title: "High Level Architecture"
resource: https://docs.nvidia.com/dynamo/v-0-7-0/design-docs/overall-architecture.md
description: Findings from the retrieved public document.
source_sha256: fadb8bca581b69bce7551f25812c6852453eb6cad724f1e149da2b7a8a043bbf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA Dynamo serves generative AI and reasoning models across multiple nodes and supports inference engines including TRT-LLM, vLLM, and SGLang. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/design-docs/overall-architecture.md)
- NVIDIA reports that separating prefill and decode for Llama 70B improved throughput per GPU by 30% in single-node tests and by more than 2× in two-node tests. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/design-docs/overall-architecture.md)
