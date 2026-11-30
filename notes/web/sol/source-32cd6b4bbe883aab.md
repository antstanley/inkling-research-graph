---
type: document
title: "Disaggregated Serving"
resource: https://docs.nvidia.com/dynamo/v1.0.2/components/router/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: 5acb11803925ec7b1ebd6c9d9935b5b92fec56818975720298b60a8e9236d7cb
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo assigns prompt processing and token generation to separate worker pools in disaggregated serving. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/disaggregated-serving.md)
- Dynamo automatically creates a prefill router when it detects a prefill worker with the same model name as a registered decode model. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/disaggregated-serving.md)
