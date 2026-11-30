---
type: document
title: "Rolling Updates"
resource: https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/rolling-update.md
description: Findings from the retrieved public document.
source_sha256: 57db308536d7eaa8223502124baee038a89a609bc3898411020ccded54bf687c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Grove- and LWS-backed deployments use their underlying resources’ native rolling update mechanisms. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/rolling-update.md)
- For Kubernetes Deployment-backed DynamoGraphDeployments, the operator appends the worker spec hash to the Dynamo namespace used by new workers, preventing discovery across worker generations. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/rolling-update.md)

## Extracted text segment 2

- A single hash covers all worker services, so a change to any worker's pod template triggers a rolling update for all workers. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/rolling-update.md)
- During a rolling update, the DGD status combines total and ready replica counts across both worker generations. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/kubernetes-deployment/deployment-guide/rolling-update.md)
