---
type: document
title: "Serving ML Model Pipelines on NVIDIA Triton Inference Server with Ensemble Models | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/serving-ml-model-pipelines-on-nvidia-triton-inference-server-with-ensemble-models
description: Findings from the retrieved public document.
source_sha256: fc89ee90ef1dbd0d99610be3a3364d7f681f5ec1f763357c2fb4f19a380289cb
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A Triton ensemble represents the inference pipeline as a directed acyclic graph that routes output tensors from one model to another. [Primary source](https://developer.nvidia.com/blog/serving-ml-model-pipelines-on-nvidia-triton-inference-server-with-ensemble-models)
- The source reports that at batch size 512, running the full pipeline on GPU increased throughput from 2,427 to 78,308 samples per second compared with CPU-only execution. [Primary source](https://developer.nvidia.com/blog/serving-ml-model-pipelines-on-nvidia-triton-inference-server-with-ensemble-models)

## Extracted text segment 2

- The preprocessing model tokenizes each text excerpt for BERT and extracts features for the random forest model. [Primary source](https://developer.nvidia.com/blog/serving-ml-model-pipelines-on-nvidia-triton-inference-server-with-ensemble-models)
- The authors report that running all inference stages on GPUs reduced end-to-end latency roughly sixfold compared with running only model inference on GPUs. [Primary source](https://developer.nvidia.com/blog/serving-ml-model-pipelines-on-nvidia-triton-inference-server-with-ensemble-models)
