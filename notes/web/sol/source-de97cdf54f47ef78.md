---
type: document
title: "Install with AICR"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/installation/install-with-aicr.md
description: Findings from the retrieved public document.
source_sha256: 5f36100a79dcc1d713834bf1ea17c6de93cc702509feb08435d4960f9e3f83d2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- AICR generates a version-locked recipe for the GPU and Dynamo stack, renders it as a deployable bundle, and checks the running cluster against the recipe. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/install-with-aicr.md)
- AICR conformance validation checks whether the cluster supports the capabilities declared in the recipe, including dynamic resource allocation, gang scheduling, and metrics collection. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/install-with-aicr.md)
