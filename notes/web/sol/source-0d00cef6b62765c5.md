---
type: document
title: "Scaling your LLM inference workloads: multi-node deployment with TensorRT-LLM and Triton on Amazon EKS | AWS HPC Blog x facebook linkedin instagram twitch youtube podcasts email Ca"
resource: https://aws.amazon.com/blogs/hpc/scaling-your-llm-inference-workloads-multi-node-deployment-with-tensorrt-llm-and-triton-on-amazon-eks/
description: Findings from the retrieved public document.
source_sha256: 5c136051d00129e2eca9e95b751dcc596490ab2cf60b19c62eff01622dfbcd42
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The post demonstrates how to run Llama 3.1 405B inference on Amazon EKS by sharding the model across two EC2 P5 instances. [Primary source](https://aws.amazon.com/blogs/hpc/scaling-your-llm-inference-workloads-multi-node-deployment-with-tensorrt-llm-and-triton-on-amazon-eks/)
- In the deployment, gang scheduling waits for every pod in a model instance to be ready before launching Triton and TensorRT-LLM. [Primary source](https://aws.amazon.com/blogs/hpc/scaling-your-llm-inference-workloads-multi-node-deployment-with-tensorrt-llm-and-triton-on-amazon-eks/)

## Extracted text segment 2

- The example configures the Kubernetes Horizontal Pod Autoscaler to use a custom metric that divides a Triton request’s queue time by its processing time after it leaves the queue. [Primary source](https://aws.amazon.com/blogs/hpc/scaling-your-llm-inference-workloads-multi-node-deployment-with-tensorrt-llm-and-triton-on-amazon-eks/)
- The EFA Kubernetes Device Plugin discovers Elastic Fabric Adapter interfaces and exposes them as resources Kubernetes can allocate. [Primary source](https://aws.amazon.com/blogs/hpc/scaling-your-llm-inference-workloads-multi-node-deployment-with-tensorrt-llm-and-triton-on-amazon-eks/)

## Extracted text segment 3

- The source demonstrates serving Llama 3.1 405B across multiple nodes on Amazon EKS using Triton Inference Server and TensorRT-LLM. [Primary source](https://aws.amazon.com/blogs/hpc/scaling-your-llm-inference-workloads-multi-node-deployment-with-tensorrt-llm-and-triton-on-amazon-eks/)
- The source reports that the Llama 3.1 405B model takes about 25 to 40 minutes to start in the example deployment. [Primary source](https://aws.amazon.com/blogs/hpc/scaling-your-llm-inference-workloads-multi-node-deployment-with-tensorrt-llm-and-triton-on-amazon-eks/)
