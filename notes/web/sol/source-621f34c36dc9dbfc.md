---
type: document
title: "Router Guide"
resource: https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-guide.md
description: Findings from the retrieved public document.
source_sha256: da5f7acbaeca67e490b12044a5e5bbb28a36c713c64a00aca614f93791e5d5f8
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Dynamo KV Router scores workers by combining a weighted estimate of prefill work with their decode load. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-guide.md)
- A nonzero router temperature lets Dynamo use softmax sampling over worker costs to vary which worker receives a request. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-guide.md)

## Extracted text segment 2

- Dynamo can assign prompt processing and token generation to separate worker pools. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-guide.md)
- In JetStream mode, new router replicas recover the cached prefix index at startup using NATS JetStream and object store snapshots. [Primary source](https://docs.nvidia.com/dynamo/v-0-9-0/components/router/router-guide.md)
