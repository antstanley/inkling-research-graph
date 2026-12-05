---
type: document
title: "Deployment Guide | LMCache"
resource: https://docs.lmcache.ai/mp/deployment.html
description: Findings from the retrieved public document.
source_sha256: 3bb95ee09dfcbd6fb3aea785cbd74dae7a18024308baf3c9f43dd15c8d25d673
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Kubernetes deployment uses a DaemonSet to run one LMCache server per node, where it serves multiple vLLM pods. [Primary source](https://docs.lmcache.ai/mp/deployment.html)
- When both the LMCache server and the vLLM worker enable isolated IPC, they can share the KV cache and coordinate CUDA events without mounting a common shared memory filesystem. [Primary source](https://docs.lmcache.ai/mp/deployment.html)

## Extracted text segment 2

- LMCache workers fall back to inline tensor transport if they cannot attach to the shared memory segment. [Primary source](https://docs.lmcache.ai/mp/deployment.html)
- LMCache uses predictable shared memory segment names to simplify cleanup, monitoring, and debugging. [Primary source](https://docs.lmcache.ai/mp/deployment.html)
