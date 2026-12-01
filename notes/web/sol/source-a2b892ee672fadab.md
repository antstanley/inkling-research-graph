---
type: document
title: "Rolling Updates"
resource: https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/rolling-update.md
description: Findings from the retrieved public document.
source_sha256: 63a316d749ffed8d4cf078cdfd1e9d43fe76b6163778a139cab7271e5b428d72
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- During managed rolling updates, the Dynamo operator appends the worker spec hash to the new workers’ Dynamo namespace, isolating service discovery by worker generation. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/rolling-update.md)
- During Grove and LWS rolling updates, old and new workers share a Dynamo namespace, so the router can pair prefill and decode workers from different generations. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/rolling-update.md)

## Extracted text segment 2

- A change to one worker's pod template triggers a rolling update for all workers because they share a single hash. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/rolling-update.md)
- During a rolling update, DGD status combines total and ready replica counts across both worker generations. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/kubernetes-deployment/deployment-guide/rolling-update.md)
