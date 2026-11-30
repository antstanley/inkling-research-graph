---
type: document
title: "Installation Guide | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/installation/install-dynamo
description: Findings from the retrieved public document.
source_sha256: c62f8fdf312200410d663236ec9ad8176aa2310c8628d23a6dd159510ac317f7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide covers the installation needed to deploy models with Dynamo on Kubernetes. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/install-dynamo)
- Shared model storage lets pods reuse model weights instead of downloading them individually. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/install-dynamo)

## Extracted text segment 2

- A ReadWriteMany persistent volume claim lets Dynamo pods share one downloaded copy of the model weights. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/install-dynamo)
- Dynamo supports Helm upgrades and downgrades within a minor release and between adjacent minor releases. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/installation/install-dynamo)
