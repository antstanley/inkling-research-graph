---
type: document
title: "Dynamo Disaggregation: Separating Prefill and Decode for Enhanced Performance"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/design-docs/disaggregated-serving.md
description: Findings from the retrieved public document.
source_sha256: 45678c4588c96ec29593c7423068e1930c969e08fb2c9a9593826b7ac42aca84
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo routes prefill to a remote engine when the uncached prefill length exceeds a configured threshold and the remote prefill queue is below its configured limit. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/design-docs/disaggregated-serving.md)
- Dynamo uses NIXL to transfer the KV cache directly between the prefill and decode engines’ GPU memory. The transfer is non-blocking, so the GPU can process other requests concurrently. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/design-docs/disaggregated-serving.md)
