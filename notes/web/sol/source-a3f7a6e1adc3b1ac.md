---
type: document
title: "Router Guide"
resource: https://docs.nvidia.com/dynamo/v-0-9-1/components/router/router-guide.md
description: Findings from the retrieved public document.
source_sha256: f3b346e476d2d0e34285111961f1cb2f403271a69862e2ae720357a70bc6ca16
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo KV Router scores each worker by combining the estimated cost of newly computed prefill blocks with the worker's decode load. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/components/router/router-guide.md)
- By default, the Dynamo KV Router tracks cache blocks through worker events. With event tracking disabled, it estimates cache state from its own routing decisions. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/components/router/router-guide.md)

## Extracted text segment 2

- Dynamo can assign prompt processing and token generation to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/components/router/router-guide.md)
- In JetStream mode, new Dynamo router replicas automatically restore the cached prefix block state at startup. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-1/components/router/router-guide.md)
