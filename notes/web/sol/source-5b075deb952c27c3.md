---
type: document
title: "Mocker Engine Architecture"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/mocker/mocker-engine-architecture.md
description: Findings from the retrieved public document.
source_sha256: 0c474c1bc7fe2382b06b4223227a981d970cb0cc415ff8ad43b883cdf28520e8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Offline prediction and live Mocker workers share the same engine. The offline replayer uses a virtual clock, while live workers use wall-clock timers. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/mocker/mocker-engine-architecture.md)
- In disaggregated simulations, the mocker models KV cache transfer between prefill and decode workers after prefill computation and before decoding. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/backends/mocker/mocker-engine-architecture.md)
