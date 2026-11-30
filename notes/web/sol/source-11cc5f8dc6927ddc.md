---
type: document
title: "Motivation behind KVBM"
resource: https://docs.nvidia.com/dynamo/v-0-7-0/components/kvbm/motivation.md
description: Findings from the retrieved public document.
source_sha256: 79fa24b4e729463e2f13ffcb33272299de9d306a9a78c8136bd756422f404523
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The source explains that offloading KV cache avoids recomputation and can shorten inference response times. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/kvbm/motivation.md)
- The source identifies CPU memory or storage as useful offload targets when the KV cache exceeds GPU memory and reuse saves more than data transfers cost. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/kvbm/motivation.md)
