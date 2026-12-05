---
type: document
title: "Managing Models with DynamoModel"
resource: https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md
description: Findings from the retrieved public document.
source_sha256: 9154cdc37a76d2d9708a9824ca3f05538bffc661450678893c3d74aac9aa4e25
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- DynamoModel represents a model deployed on Dynamo as a Kubernetes custom resource. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)
- The Dynamo operator creates a Kubernetes Service to track the pods it discovers for the base model. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)

## Extracted text segment 2

- The deployment guide describes how to deploy base models and LoRA adapters together using DynamoGraphDeployment and DynamoModel. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)
- The Dynamo operator discovers model endpoints through an automatically created Service and calls the LoRA load API on each endpoint. [Primary source](https://docs.nvidia.com/dynamo/v1.1.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)
