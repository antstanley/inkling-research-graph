---
type: document
title: "Disaggregated Serving"
resource: https://docs.nvidia.com/dynamo/v1.1.1/design-docs/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: 4a2834b5eee37103dffdcec325947f64584890cea15ce4c3020f75d03c2631c1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LLM prefill and decode have different compute and memory requirements, so Dynamo assigns them to specialized engines that can use different hardware configurations. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/disaggregated-serving.md)
- Dynamo uses NIXL to move the KV cache directly between the prefill and decode engines’ GPU memory while GPU forward passes continue serving other requests. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/disaggregated-serving.md)
