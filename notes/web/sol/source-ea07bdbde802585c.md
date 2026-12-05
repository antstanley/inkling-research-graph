---
type: document
title: "Disaggregated Serving"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: 836de80c8faeb669bf57da1728c0f65e415bb140ad9ecb20294270fb3790b210
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's disaggregated serving assigns prompt processing and token generation to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/disaggregated-serving.md)
- With topology-aware KV transfer enabled, the prefill router uses the selected prefill worker's runtime topology metadata to set routing constraints before the request reaches the decode router. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/disaggregated-serving.md)
