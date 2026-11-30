---
type: document
title: "Expose the Frontend"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/expose-the-frontend.md
description: Findings from the retrieved public document.
source_sha256: 281c6c3ec4760fcdfdab3e26d474188cccf6837479ef2920fcbd8e7114f17b4a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo operator creates a Kubernetes ClusterIP Service on port 8000 for the Frontend across API versions. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/expose-the-frontend.md)
- The Gateway API Inference Extension uses an Endpoint Picker Plugin to make model-aware routing decisions for one or more deployments. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/expose-the-frontend.md)
