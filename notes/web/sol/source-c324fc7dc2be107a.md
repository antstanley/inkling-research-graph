---
type: document
title: "Solar Open2 250B | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/solar-open2-250b
description: Findings from the retrieved public document.
source_sha256: cf2e1b788be3133c7f72be4d8316c0ed848530938938ee48f300f2090c4a011d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The disaggregated serving profile uses one prefill worker and two decode workers across eight B200 GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/solar-open2-250b)
- The recipe reports median time to first token of 308 ms for aggregated serving at concurrency 20 and 2,277 ms for disaggregated serving at concurrency 44. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/solar-open2-250b)
