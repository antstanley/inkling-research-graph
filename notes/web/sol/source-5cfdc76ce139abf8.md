---
type: document
title: "Multinode Deployment Guide"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/kubernetes-deployment/multinode/multinode-deployments.md
description: Findings from the retrieved public document.
source_sha256: 295533c857e8d09e8c67eb3491d79ca0910c6805a556c51fb992095c1625b3db
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide explains how to distribute Dynamo workloads across multiple physical nodes. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/kubernetes-deployment/multinode/multinode-deployments.md)
- The Dynamo operator uses Ray to distribute vLLM workloads that use tensor or pipeline parallelism across nodes. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/kubernetes-deployment/multinode/multinode-deployments.md)

## Extracted text segment 2

- The operator automatically sets the environment variables needed for vLLM compilation caching. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/kubernetes-deployment/multinode/multinode-deployments.md)
- For other backends, the operator creates cache volume mounts, and users may need to configure the environment separately. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/kubernetes-deployment/multinode/multinode-deployments.md)
