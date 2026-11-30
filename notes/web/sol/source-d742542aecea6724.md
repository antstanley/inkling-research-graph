---
type: document
title: "Overall Architecture"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/overview.md
description: Findings from the retrieved public document.
source_sha256: 5ebb71d54e7732513660b3d0123e541d3cdde349c2600b621b159b7448d957e9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo is a distributed runtime for serving generative AI models across inference backends such as SGLang, TRT-LLM, and vLLM. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/overview.md)
- Dynamo separates prefill and decode so their worker pools can scale independently. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/overview.md)
