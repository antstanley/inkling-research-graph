---
type: document
title: "Global Planner Deployment Guide"
resource: https://docs.nvidia.com/dynamo/v1.2.0/components/planner/global-planner-guide.md
description: Findings from the retrieved public document.
source_sha256: 96b7bd64aa3a923ae8754574a668ea85283b268aac1bd6f999721691aa3e9b46
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- GlobalPlanner centralizes scaling for multiple DGDs across both separate-endpoint and shared-endpoint deployments. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/planner/global-planner-guide.md)
- In the shared-endpoint architecture, each local planner reads its pool’s router metrics and requests scaling from GlobalPlanner, which applies Kubernetes replica changes centrally. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/planner/global-planner-guide.md)

## Extracted text segment 2

- In GlobalPlanner deployments, each pool's Planner forecasts demand using Prometheus metrics from its own LocalRouter. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/planner/global-planner-guide.md)
- GlobalRouter loads the pool namespaces and a separate routing grid for each request type from a JSON configuration. [Primary source](https://docs.nvidia.com/dynamo/v1.2.0/components/planner/global-planner-guide.md)
