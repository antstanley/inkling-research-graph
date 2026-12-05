---
type: document
title: "dynamo/docs/fern/pages/kubernetes/kv-aware-routing/gateway-api.mdx at main · ai-dynamo/dynamo · GitHub"
resource: https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/kubernetes/kv-aware-routing/gateway-api.mdx
description: Findings from the retrieved public document.
source_sha256: c3425e0c823ccfe16a778e1d34022d7bdc3d604647ea77515a22c45508c59164
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide describes a Kubernetes Gateway that forwards inference requests to workers selected by the Dynamo Endpoint Picker Plugin. [Primary source](https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/kubernetes/kv-aware-routing/gateway-api.mdx)
- The guide describes a blue/green migration that verifies a second deployment through an isolated canary route before switching production traffic to the Rust endpoint picker. [Primary source](https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/kubernetes/kv-aware-routing/gateway-api.mdx)

## Extracted text segment 2

- The blue/green rollout uses a canary request and logs to verify that the new EPP selects an endpoint before production traffic switches pools. [Primary source](https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/kubernetes/kv-aware-routing/gateway-api.mdx)
- The in-place migration updates EPP pods through a Kubernetes rolling update behind the existing Service. [Primary source](https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/kubernetes/kv-aware-routing/gateway-api.mdx)
