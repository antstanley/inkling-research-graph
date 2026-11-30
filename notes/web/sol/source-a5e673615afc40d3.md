---
type: document
title: "Ragged Batching — NVIDIA Triton Inference Server"
resource: https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/ragged_batching.html
description: Findings from the retrieved public document.
source_sha256: 81cdd3ebe154ef7608a88266a72dd2cdb67b8298d710c009d10255177ed541c1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Triton lets clients batch requests with different shapes for designated inputs without explicitly padding those inputs. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/ragged_batching.html)
- In the source's example, Triton generates the offsets 3, 7, and 12 to mark where each request's data ends in the concatenated tensor. [Primary source](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/user_guide/ragged_batching.html)
