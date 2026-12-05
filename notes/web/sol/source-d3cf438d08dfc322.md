---
type: document
title: "Install Substrate"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/agent-sandboxes/install-substrate.md
description: Findings from the retrieved public document.
source_sha256: 876a63b2bf01fe598434fe051d31b71ba7b5440a6eea363813951268b41f421e
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The guide covers deploying Agent Substrate’s control plane and node runtime on Kubernetes, with an in-cluster RustFS object store for snapshots by default. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/agent-sandboxes/install-substrate.md)
- Substrate stores control-plane records, including actor lifecycle state and worker assignments, in PostgreSQL. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/agent-sandboxes/install-substrate.md)

## Extracted text segment 2

- Substrate snapshots can capture actor memory and writable filesystems. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/agent-sandboxes/install-substrate.md)
- The Substrate API server plugin manages stored snapshots, while the node plugin transfers their contents in both directions. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/agent-sandboxes/install-substrate.md)

## Extracted text segment 3

- The installer reads the plugin configuration before waiting for readiness. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/agent-sandboxes/install-substrate.md)
- The installation guide expects one atelet Pod on each eligible sandbox node. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/agent-sandboxes/install-substrate.md)
