---
type: document
title: "Apply the DynamoModel"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md
description: Findings from the retrieved public document.
source_sha256: bef05cac500ab6bf2625b088dabd12b42c25b37b646a14380a841f83711e6d4f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- DynamoModel is a Kubernetes custom resource that represents a machine learning model deployed on NVIDIA Dynamo. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)
- The DynamoModel operator creates a Kubernetes Service to track pods serving the base model. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)

## Extracted text segment 2

- DynamoGraphDeployment provisions the base model infrastructure, and DynamoModel manages operations such as loading LoRA adapters. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)
- The DynamoModel operator discovers endpoints through an automatically created Service and calls the LoRA load API on each endpoint. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)
