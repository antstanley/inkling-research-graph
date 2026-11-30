---
type: document
title: "SLA-based Planner"
resource: https://docs.nvidia.com/dynamo/v-0-7-0/components/planner/sla-based-planner.md
description: Findings from the retrieved public document.
source_sha256: 5635904afedccb769ab7fadca48a599d5938e541975276acd9cec827aa54aa2f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The SLA planner monitors inference performance and adjusts prefill and decode worker counts to meet targets for time to first token and inter-token latency. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/planner/sla-based-planner.md)
- The SLA planner forecasts request volume and input and output sequence lengths for the next scaling interval. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/planner/sla-based-planner.md)
