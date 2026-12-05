---
type: document
title: "SLA-Driven Profiling and Planner Deployment Quick Start Guide"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-planner-quick-start.md
description: Findings from the retrieved public document.
source_sha256: e6aff51204e44100115133c85b1eea4350027dfb600e14b13f4a4e1a3449880e
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A DynamoGraphDeploymentRequest is a Kubernetes custom resource for requesting model deployments with performance targets and resource constraints. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-planner-quick-start.md)
- Dynamo measures performance during online profiling and uses AI Configurator estimates during offline profiling. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-planner-quick-start.md)

## Extracted text segment 2

- Dynamo profiles the real backend and uses the resulting performance data to simulate GPU timing in mocker deployments. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-planner-quick-start.md)
- The DGDR controller generates a DynamoGraphDeployment with parallelism settings selected from profiling and an SLA planner for autoscaling. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/planner/sla-planner-quick-start.md)
