---
type: document
title: "vLLM-Omni Disaggregated Multi-Stage Serving"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/v-llm-omni-disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: a0b16f98ca5d5bf5e4090124e2bcf99b746cb1e95549d1e01297a1d818df7e36
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- In vLLM-Omni disaggregated serving, each model stage runs in a separate process on a dedicated GPU, allowing stages to scale independently. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/v-llm-omni-disaggregated-serving.md)
- The router passes connector references unchanged to the next stage, which retrieves its inputs directly from the connector. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/v-llm/v-llm-omni-disaggregated-serving.md)
