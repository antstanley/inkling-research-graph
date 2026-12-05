---
type: document
title: "SLA-Driven Profiling and Planner Deployment Quick Start Guide"
resource: https://docs.nvidia.com/dynamo/v-0-7-1/components/planner/sla-planner-quick-start.md
description: Findings from the retrieved public document.
source_sha256: 531d4e9f0663e51b6e4d88162be6b0c2fe59f68633cfac17567fd48cce934912
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A DynamoGraphDeploymentRequest is a Kubernetes custom resource for requesting model deployments with performance and resource constraints. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/planner/sla-planner-quick-start.md)
- The guide gives a duration of 2–4 hours for online profiling, which uses live measurements, and 20–30 seconds for offline profiling, which uses AI Configurator estimates. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/planner/sla-planner-quick-start.md)

## Extracted text segment 2

- The DGDR controller uses profiling results to select TP configurations for the DGD it generates. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/planner/sla-planner-quick-start.md)
- The planner uses frontend request metrics from Prometheus to make scaling decisions. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-1/components/planner/sla-planner-quick-start.md)
