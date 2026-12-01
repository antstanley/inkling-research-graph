---
type: document
title: "Disaggregated Serving"
resource: https://docs.nvidia.com/dynamo/v1.1.1/components/router/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: b359bf68f2462291c7dee8d60e5b2bda1cd3efd9beb9cab9fdbfd8c16d72d1ca
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses separate worker pools for prompt processing and token generation in disaggregated serving. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/disaggregated-serving.md)
- The prefill router falls back to decode-only mode when prefill fails or no prefill workers are available. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/disaggregated-serving.md)
