---
type: document
title: "Disaggregated Serving Guide"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: 9c9f436a347b679c65bacacf255ee04b20e3823c04de4eeaa989f0059bb28046
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- AIConfigurator ranks Dynamo deployment configurations for both aggregated and disaggregated serving. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/disaggregated-serving.md)
- In its aggregated vLLM benchmark on eight H200 GPUs, the guide reports an average time to first token of 209 ms, compared with AIConfigurator’s prediction of 509 ms. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/disaggregated-serving.md)

## Extracted text segment 2

- In disaggregated serving, prefill workers pass the KV cache to decode workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/disaggregated-serving.md)
- The source reports that without RDMA, time to first token rose from 355 milliseconds to more than 10 seconds. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/user-guides/disaggregated-serving.md)
