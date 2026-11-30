---
type: document
title: "DynoSim Architecture"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/simulation/dyno-sim-architecture.md
description: Findings from the retrieved public document.
source_sha256: 3216e90cd031fa448a4e4e16f8982b2df4d5e1f464c4712b2cf5059eff9da919
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- DynoSim connects a workload driver to one or more Mocker engine cores and captures request and token timing for analysis. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/simulation/dyno-sim-architecture.md)
- DynoSim uses a shared event loop in aggregated simulations and models prefill and decode as separate pools in disaggregated simulations. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/concepts/simulation/dyno-sim-architecture.md)
