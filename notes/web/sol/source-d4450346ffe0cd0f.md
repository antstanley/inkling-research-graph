---
type: document
title: "Planner Guide"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/components/planner/planner-guide.md
description: Findings from the retrieved public document.
source_sha256: 5a52177966d655f3a9fb687caa3f82867c3a7048ac07cb7f0ea9c868870f48e1
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A DynamoGraphDeploymentRequest is a Kubernetes custom resource that specifies performance and resource constraints for model deployment. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/planner/planner-guide.md)
- The Dynamo SLA Planner uses frontend request metrics from Prometheus to inform worker scaling decisions. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/planner/planner-guide.md)

## Extracted text segment 2

- Each scaling decision specifies target worker counts for the prefill and decode stages and carries an incrementing identifier. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/planner/planner-guide.md)
- Profiling jobs store essential data in Kubernetes ConfigMaps by default. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/planner/planner-guide.md)
