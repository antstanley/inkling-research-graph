---
type: document
title: "Nemotron 3.5 Super VL | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl
description: Findings from the retrieved public document.
source_sha256: 3da9f3511a89b61aeb1659ae5a1aca05fb3ce0b7e797cc5a85abf04bfce76420
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide covers serving NVIDIA Nemotron 3.5 Super VL with Dynamo using either vLLM or TensorRT-LLM. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl)
- The guide says workers load a checkpoint of about 70 GiB before reporting readiness. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl)

## Extracted text segment 2

- The benchmark job reads the workload trace and tokenizer from the shared model cache persistent volume claim. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl)
- The source reports that the disaggregated VR200 7P4D configuration delivered 10.3% more output tokens per GPU than the aggregated configuration at the same GPU count in separate runs. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-super-vl)
