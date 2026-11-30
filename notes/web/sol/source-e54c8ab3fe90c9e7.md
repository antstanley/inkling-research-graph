---
type: document
title: "Nemotron 3.5 Super VL"
resource: https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl.md
description: Findings from the retrieved public document.
source_sha256: b366223b2f74dc37992c76a31101fb2697381dcb7267a1d1e43ad70993d36be1
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Dynamo deployment recipes serve NVIDIA Nemotron 3.5 Super VL using either vLLM or TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl.md)
- In one deployment variant, each worker downloads the model checkpoint into its own emptyDir volume at startup. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl.md)

## Extracted text segment 2

- The source reports that deployment workers load a checkpoint of approximately 70 GiB before signaling readiness. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl.md)
- The VR200 benchmark replays multi-turn agentic traces from SWE-bench Pro. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl.md)

## Extracted text segment 3

- Each worker downloads its own copy of the model checkpoint into an emptyDir volume. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl.md)
- In the disaggregated deployment, prefill workers offload 200 GB of key-value cache per worker to CPU memory. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl.md)
