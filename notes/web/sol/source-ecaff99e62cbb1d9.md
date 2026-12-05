---
type: document
title: "Write Custom Routing Strategies"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/write-custom-routing-strategies.md
description: Findings from the retrieved public document.
source_sha256: e8e03f4f4174e1ba63d59daca1b104fd4d2e176109ff46b9e29daa6e4743c735
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Dynamo runs custom worker filters in declaration order before scoring. Selection returns an error if every worker is filtered out. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/write-custom-routing-strategies.md)
- Dynamo adds the costs from all configured scorers for each remaining worker. The picker receives those totals and selects one worker. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/write-custom-routing-strategies.md)

## Extracted text segment 2

- Dynamo builds a worker selection policy for each routing partition by invoking the configured factory once for that partition. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/write-custom-routing-strategies.md)
- Dynamo computes optional per-worker signals on demand when a filter, scorer, or picker requests the corresponding signal group. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/write-custom-routing-strategies.md)

## Extracted text segment 3

- Dynamo updates a soft session binding to the selected worker once dispatch returns a response stream. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/write-custom-routing-strategies.md)
- Dynamo exposes raw GPU, CPU, and disk overlap counts to custom scorers, which decide how to combine them. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/write-custom-routing-strategies.md)

## Extracted text segment 4

- Preparing classifier input copies the supplied hash sequence on every eligible scheduling attempt, including retries that reuse cached classification overrides. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/write-custom-routing-strategies.md)
- The experimental resident block count includes blocks that prefix matching can no longer reach until their removal events are applied. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/router/write-custom-routing-strategies.md)
