---
type: document
title: "Planner"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/components/planner/overview.md
description: Findings from the retrieved public document.
source_sha256: ee185971dd7c49a9badc08450bc494d58f84b511ee49727dbbff90212e2eff42
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The planner uses KV cache load and prefill queue size to determine when to increase or decrease the number of vLLM workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/planner/overview.md)
- SLA-based scaling uses predictive models and performance interpolation to help meet TTFT and ITL targets. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/planner/overview.md)
