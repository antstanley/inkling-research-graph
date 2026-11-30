---
type: document
title: "Managing Models with DynamoModel"
resource: https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md
description: Findings from the retrieved public document.
source_sha256: 9a917740e01020400fef760527f4b6bf9dd80d8e96a211e6e31fc6a63ec74c51
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- DynamoModel is a Kubernetes custom resource that represents a machine learning model deployed on Dynamo. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)
- The Dynamo operator creates a Kubernetes Service to track pods serving the base model. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)

## Extracted text segment 2

- DynamoGraphDeployment provisions pods and services, while DynamoModel manages LoRA adapter loading. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)
- The operator automatically discovers service endpoints for LoRA adapters. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/kubernetes-deployment/deployment-guide/managing-models-with-dynamo-model.md)
