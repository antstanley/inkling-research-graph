---
type: document
title: "Mocker CLI Reference"
resource: https://docs.nvidia.com/dynamo/dev/reference/components/mocker-cli-reference.md
description: Findings from the retrieved public document.
source_sha256: 46a414dc107df056bd3154308856aeba77610b821cc622e38662631cc619a585
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Mocker runs a simulated worker that registers with the frontend, publishes KV events, and exercises the router and planner without a GPU. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/mocker-cli-reference.md)
- The vLLM mocker simulates offloading KV cache blocks to host memory and restores them when a later request hits the cached prefix. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/mocker-cli-reference.md)

## Extracted text segment 2

- AISimulate saves a separate model for each of the three worker types and lets all Mocker workers use the same manifest. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/mocker-cli-reference.md)
- For one request with 100 input tokens, the source reports a prefill estimate of 18.0 ms, a measured time of 19.5 ms, and an earlier lookup-table estimate of 0.6 ms. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/mocker-cli-reference.md)
