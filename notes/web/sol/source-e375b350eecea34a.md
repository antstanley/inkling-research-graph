---
type: document
title: "Deploying NVIDIA Triton at Scale with MIG and Kubernetes | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/deploying-nvidia-triton-at-scale-with-mig-and-kubernetes
description: Findings from the retrieved public document.
source_sha256: 24aa11132968bac9d2fb5eda93921415afb6b8b817e357a9fb4241415b76ca9e
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- NVIDIA Multi-Instance GPU partitions a physical GPU into isolated instances, each with its own memory and compute resources. [Primary source](https://developer.nvidia.com/blog/deploying-nvidia-triton-at-scale-with-mig-and-kubernetes)
- The article describes a Kubernetes Horizontal Pod Autoscaler that uses average inference queue time to adjust the Triton deployment between one and seven replicas. [Primary source](https://developer.nvidia.com/blog/deploying-nvidia-triton-at-scale-with-mig-and-kubernetes)

## Extracted text segment 2

- The source describes a Prometheus setup that collects NVIDIA Triton metrics every 10 seconds. [Primary source](https://developer.nvidia.com/blog/deploying-nvidia-triton-at-scale-with-mig-and-kubernetes)
- In the example, Kubernetes uses a custom metric representing the average inference queue time over the previous 30 seconds to adjust the number of Triton replicas. [Primary source](https://developer.nvidia.com/blog/deploying-nvidia-triton-at-scale-with-mig-and-kubernetes)

## Extracted text segment 3

- The article demonstrates how to deploy Triton Inference Servers at scale on Kubernetes using Multi-Instance GPU (MIG). [Primary source](https://developer.nvidia.com/blog/deploying-nvidia-triton-at-scale-with-mig-and-kubernetes)
- The article reports that NGINX Plus distributed inference traffic evenly across all pods as the autoscaler increased the deployment from one pod to seven. [Primary source](https://developer.nvidia.com/blog/deploying-nvidia-triton-at-scale-with-mig-and-kubernetes)
