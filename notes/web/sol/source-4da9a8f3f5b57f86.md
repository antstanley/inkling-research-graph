---
type: document
title: "Auto Deploy with DGDR"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough.md
description: Findings from the retrieved public document.
source_sha256: 3ebb9d7ca52a6ab996f4f449d508d99f8a6d301a1c8a2b15ec547e7729ac53e1
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's profiler analyzes the cluster's GPUs and uses the DGDR's model and workload specifications to select a configuration and generate a DynamoGraphDeployment. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough.md)
- The Planner autoscales disaggregated deployments by adjusting prefill and decode replica counts in response to traffic changes to meet service-level targets. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough.md)

## Extracted text segment 2

- The Planner uses internal queue depth to guide scaling in throughput and latency modes. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough.md)
- The profiler adds GPU counts from the selected configuration to its copy of the Planner configuration. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/auto-deployment/dgdr-walkthrough.md)
