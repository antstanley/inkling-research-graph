---
type: document
title: "Configuration and Tuning"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md
description: Findings from the retrieved public document.
source_sha256: 92be48a7a301a0bc0967965831beda4b0f9d6c32371b717fff19ad88de21d203
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- When a worker set advertises router settings, those settings replace the Frontend defaults for requests routed to that set. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)
- A worker-selection policy chooses which eligible worker handles a request. Dynamo continues to manage discovery, eligibility, and queueing. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)

## Extracted text segment 2

- Dynamo lets prefill and decode pools use different worker-selection policies. A role omitted from the configuration uses the built-in selector. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)
- Dynamo defines one queue per policy class and configures each class's deficit round-robin quantum independently. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)

## Extracted text segment 3

- ThunderAgent queues requests by session, so a request bound to a busy rank delays only later turns from that session. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)
- The router scales each class's queue limit by multiplying its configured per-worker limit by the current number of discovered endpoints. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)

## Extracted text segment 4

- Dynamo routers share session-affinity bindings through Runtime events and republish them when a request lease ends so peer routers can restart their idle timers. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)
- The AIS prefill load model uses a predicted duration to reduce the load attributed to the oldest active prefill request over time. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)

## Extracted text segment 5

- Predict-on-route scores each worker using the larger prefix overlap from the event-driven primary indexer and a short-lived local indexer, helping requests that share a prefix reuse the same worker. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)
- The experimental approximate LRU policy models each worker rank’s advertised KV cache capacity and evicts the least recently used unreferenced blocks under pressure. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)

## Extracted text segment 6

- Each successful router policy update or reset increments the configuration revision. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)
- A rebuilt router gets a new instance ID and starts with its configured startup values. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/configuration-and-tuning.md)
