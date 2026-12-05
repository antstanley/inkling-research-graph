---
type: document
title: "dynamo.planner"
resource: https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md
description: Findings from the retrieved public document.
source_sha256: ff9654a4572f6f1a14238d2ce6c78764e5864d8405ce504ad2907e50928f2fe7
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- A batch drain decision caps the rate of new batch admissions until its lease expires. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)
- DeploymentValidationError collects multiple deployment validation failures into one exception. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)

## Extracted text segment 2

- GlobalPlannerConnector sends the centralized GlobalPlanner a scaling request containing the desired replica configurations. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)
- The pool planner reads ready replica counts and rollout stability from its own DynamoGraphDeployment through the local Kubernetes connector. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)

## Extracted text segment 3

- The Kubernetes connector reports a GPU count per engine for each of the prefill and decode components. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)
- Newer operators record the effective runtime namespace in the worker component's status. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)

## Extracted text segment 4

- VirtualConnector sends scaling decisions through the runtime coordinator so the deployment environment can apply them. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)
- PlannerScalingState holds the in-memory scaling state shared by all planner modes. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)

## Extracted text segment 5

- When power awareness is enabled, the Dynamo planner requires each managed worker role to declare a per-GPU power cap. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)
- The virtual connector uses runtime endpoint discovery to identify active workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)

## Extracted text segment 6

- In Kubernetes mode, WorkerInfo uses DynamoWorkerMetadata resources first, falls back to parsing DGD container arguments, and uses hard-coded defaults as a last resort. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)
- The batch scheduler computes a deterministic plan from a single snapshot and treats missing or invalid worker state as stale capacity. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/planner.md)
