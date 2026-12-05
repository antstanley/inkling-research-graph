---
type: document
title: "API Reference"
resource: https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md
description: Findings from the retrieved public document.
source_sha256: 5b35a7bdc3d0471da2b5e10e86ce7d9531824998d29efa9b7819af10caa3028b
reading_scope: Full extracted publisher body
reviewed_chunks: 24
---

## Extracted text segment 1

- DynamoGraphDeploymentRequest gives users an interface for deploying machine learning models according to service-level agreements. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- The WaitForCheckpoint startup policy delays worker replicas until the component's checkpoint is ready, then starts them from that checkpoint. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 2

- When the scaling adapter is enabled, external autoscalers adjust the Dynamo service's replica count through the Scale subresource. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- Dynamo creates a headless service for endpoint discovery when a component specifies a model reference. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 3

- KvTransferPolicy uses topology-aware routing to direct KV-cache transfers between prefill and decode workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- A DynamoGraphDeploymentRequest's specification becomes immutable when profiling begins. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 4

- UseMocker deploys simulated engines that use profiling data to mimic backend timing without GPUs. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- The scaling adapter exposes the Kubernetes scale subresource for individual DynamoGraphDeployment services so HPA, KEDA, and custom autoscalers can scale them. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 5

- The scaling adapter synchronizes its current replica count from the target service in the DynamoGraphDeployment. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- DynamoPoolRelay deploys active-active relay pods for a single DynamoGraphDeployment. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 6

- Worker failover uses an active engine and a standby engine in the same pod when intraPod mode is selected. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- KvTransferPolicy uses worker topology to route KV-cache transfers from prefill workers to decode workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 7

- Under preferred enforcement, higher PreferredWeight values favor routing within the same domain, while worker load and other routing inputs still influence selection. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- Changing the restart ID triggers a graph deployment restart using the configured strategy. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 8

- A service completes its rolling update once all new replicas are ready and all old replicas have been scaled down. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- When enabled, the Dynamo scaling adapter manages the replicas field so external autoscalers can adjust replica counts through the Scale subresource. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 9

- CompilationCacheConfig uses a persistent volume claim for a component’s compilation cache. The operator configures mount paths and environment variables for the selected backend. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- With WaitForCheckpoint, worker replicas stay at zero until the checkpoint is ready, then start from that checkpoint. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 10

- For multinode components, admission fills in and saves omitted role replica counts, with one leader and one fewer worker than the total node count. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- In Dynamo sidecar mode, the main container runs the inference engine and the runtime init container receives Dynamo defaults for environment, identity, system ports, and probes. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 11

- When a component specifies modelRef, a headless service is created to discover its endpoints. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- An explicit roles list for a multinode component requires exactly one leader role and one worker role. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 12

- The api server uses the Dynamo operator’s conversion webhook to translate DynamoGraphDeployment objects between the served v1alpha1 version and the storage version, v1beta1. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- DynamoGraphDeploymentRequest can automatically create a DynamoGraphDeployment once profiling finishes. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 13

- The scaling adapter exposes the Kubernetes scale subresource so autoscalers can scale individual DynamoGraphDeployment components. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- With AutoApply disabled, the generated deployment specification is saved in the request status for manual review and application. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 14

- The rollingUpdate field tracks operator-managed updates in single-node deployments that run without Grove. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- The source documents a temporary cap of 32 GPUs on the automatically derived budget to limit the profiler's search space. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 15

- When NumGPUsPerNode is omitted, it defaults to the largest GPU count among discovered nodes of the selected GPU type. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- KvTransferPolicy uses the selected prefill worker's topology to route KV-cache transfers to decode workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 16

- The profiler merges a DynamoGraphDeployment override using the schema for the API version declared by the override. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- The placement score uses the lowest score across placement units to represent the graph's worst placement. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 17

- Component-level topology constraints inherit the deployment's topology profile. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- AISimRunStatus records the exact recommendation input used for a run. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 18

- Each deployment candidate is evaluated using either synthetic static traffic or a recorded trace. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- DynamoGraphDeploymentRunSpec stores a fixed copy of the accepted deployment request specification. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 19

- For scalar searches, CandidateRefs lists the current candidates in rank order with the best candidate first. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- The GPU budget caps the total number of GPUs that a single candidate can use. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 20

- ObjectiveSpec supports single-metric scalar optimization and two-metric Pareto search. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- By default, AISimulate replays recorded requests in open loop using their original arrival times. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 21

- The seccomp profile for checkpoint and restore pods blocks io_uring system calls. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- Dynamic Resource Allocation auto-detection checks only whether the resource.k8s.io/v1 API is registered on the Kubernetes API server. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 22

- The Dynamo operator generates mesh-specific resources for EPP components, such as Istio DestinationRules, to prevent double TLS when sidecar proxies connect. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- The documentation gives worker components a default two-hour startup probe allowance to accommodate long model loading times. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 23

- The operator adjusts health probes for multinode deployments according to the backend framework and each node's role. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- Strict namespace prefix matching prevents a Dynamo frontend from discovering workers in another deployment with an ordinary overlapping name in the same Kubernetes namespace. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)

## Extracted text segment 24

- The Dynamo operator uses a shared base container and pod specification across all component types. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
- User-specified liveness, readiness, and startup probes take precedence over the Dynamo operator's defaults. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/kubernetes/full-api-reference.md)
