---
type: document
title: "Google Kubernetes Engine (GKE)"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/installation/managed-kubernetes/gcp/gke-setup.md
description: Findings from the retrieved public document.
source_sha256: 1dbe39aeb0429d1c146c45ac26b293c6a62d3109f201057b85ba4eabb8130c9d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The guide uses Qwen3-0.6B to demonstrate disaggregated inference with Dynamo and vLLM on Google Kubernetes Engine. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/managed-kubernetes/gcp/gke-setup.md)
- The guide requires changes to the decoder container's library and executable search paths so it can locate the GPU driver on Google Kubernetes Engine. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/managed-kubernetes/gcp/gke-setup.md)
