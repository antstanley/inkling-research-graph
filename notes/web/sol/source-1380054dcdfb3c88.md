---
type: document
title: "Triton Response Cache — NVIDIA Triton Inference Server"
resource: https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/response_cache.html
description: Findings from the retrieved public document.
source_sha256: 554daafc05ba00456fa833f02834085ca8e9249460212a6a448e55907d3d24a4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Triton looks up cached inference results using a hash that includes the model name, model version, and model inputs. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/response_cache.html)
- A Triton model uses response caching only when caching is enabled on the server and in the model configuration. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/response_cache.html)
