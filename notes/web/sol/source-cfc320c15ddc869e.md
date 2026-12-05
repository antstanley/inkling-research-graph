---
type: document
title: "SGLang Deployment Templates"
resource: https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/sg-lang.md
description: Findings from the retrieved public document.
source_sha256: ee5b5e344cd042a0d970b0388d16d82d82ee19d5d84fe7a9e997f4a882263387
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- NVIDIA’s Dynamo documentation groups SGLang deployment manifests by serving topology. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/sg-lang.md)
- In the aggregated GPU Memory Service example, the operator injects a sidecar init container. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/sg-lang.md)

## Extracted text segment 2

- The SGLang deployment configures separate decode and prefill components, each spanning two nodes. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/sg-lang.md)
- The configuration selects NIXL as the transfer backend for both decode and prefill. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/kubernetes-templates/dgd/sg-lang.md)
