---
type: document
title: "Deploy on Intel GPUs with DRA"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-on-intel-gp-us.md
description: Findings from the retrieved public document.
source_sha256: 6fb886ebb5243d9b5fec802392f5fe87e762e15c65159246f80159060502159e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The tutorial adapts an aggregated Dynamo vLLM deployment to use Intel GPUs through Kubernetes Dynamic Resource Allocation. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-on-intel-gp-us.md)
- Each worker pod that references the ResourceClaimTemplate receives its own generated ResourceClaim. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/deploy-on-intel-gp-us.md)
