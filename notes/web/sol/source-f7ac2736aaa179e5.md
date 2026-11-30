---
type: document
title: "Planner Retune: Staying on the Pareto Frontier as Traffic Drifts"
resource: https://docs.nvidia.com/dynamo/dev/digest/planner-retune.md
description: Findings from the retrieved public document.
source_sha256: a256a425ece34193abde2884e4731da12ac83807e2903afd7ff41c1afdb87c7a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Planner Retune uses AISim to replay recent production traffic against candidate KV-router and Planner settings, then applies the selected settings without restarting the deployment. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/planner-retune.md)
- In simulations with RAG and reasoning traffic switching in either order, the source reports that retuning took one window to adapt and raised next-day goodput per GPU by 11.5% and 10.9%. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/planner-retune.md)

## Extracted text segment 2

- The source reports that jointly retuning the router and SLA Planner increased goodput per GPU by 10.8% over a simulated day of RAG traffic. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/planner-retune.md)
- In the second hour of the H200 autoscaling experiment, the source reports 4.6% higher goodput per GPU with retuning and 68.6% of requests within SLA, compared with 62.5% without retuning. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/planner-retune.md)
