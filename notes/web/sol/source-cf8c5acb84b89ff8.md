---
type: document
title: "Boosting AI Model Inference Performance on Azure Machine Learning | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/boosting-ai-model-inference-performance-on-azure-machine-learning
description: Findings from the retrieved public document.
source_sha256: d3bb961811d57c945ff99e2033a721a5e9dfff5b93a83a4948b39b486195f1c2
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The article reports that tuning a PyTorch BERT SQuAD model with OLive and Triton Model Analyzer increased throughput by more than tenfold over the unoptimized baseline on a single V100 GPU. [Primary source](https://developer.nvidia.com/blog/boosting-ai-model-inference-performance-on-azure-machine-learning)
- Triton Model Analyzer evaluates batch sizes and model concurrency settings against constraints such as latency, throughput targets, and memory usage. [Primary source](https://developer.nvidia.com/blog/boosting-ai-model-inference-performance-on-azure-machine-learning)

## Extracted text segment 2

- The profiling command tests 25 combinations of dynamic batching and model concurrency settings at each concurrent inference request level. [Primary source](https://developer.nvidia.com/blog/boosting-ai-model-inference-performance-on-azure-machine-learning)
- The source reports that OLive and Triton Model Analyzer together increased BERT inference throughput by about 10x over the untuned baseline on an Azure VM with one NVIDIA V100 GPU. [Primary source](https://developer.nvidia.com/blog/boosting-ai-model-inference-performance-on-azure-machine-learning)
