---
type: document
title: "Runtime Containers"
resource: https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/runtime-containers.md
description: Findings from the retrieved public document.
source_sha256: c620c86d7c86a9978da197b215415901a0a798b11e9f130cff914790080da63e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo uses one container build flow to package its runtime with either a built-in inference engine or a custom backend. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/runtime-containers.md)
- Kubernetes admission derives the Dynamo runtime version from the component’s main container image tag. An explicit override supplies the version when the tag is absent or fails to identify the packaged runtime. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/runtime-containers.md)
