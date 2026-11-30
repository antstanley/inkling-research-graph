---
type: document
title: "Model Deployment"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/introduction.md
description: Findings from the retrieved public document.
source_sha256: a22781e64b8c8e0ccf91bcb47b7dfff166f46083d2a69cf1086fa84f6c39bdd3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Applying a DynamoGraphDeployment resource triggers the Dynamo operator to create and manage Kubernetes workloads and services for model serving. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/introduction.md)
- Dynamo's disaggregated serving topology runs prefill and decode in separate worker pools so each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/introduction.md)
