---
type: document
title: "KV Router"
resource: https://docs.nvidia.com/dynamo/v-0-7-0/components/router.md
description: Findings from the retrieved public document.
source_sha256: 9fe13538d30637c1e6a5e5d46cebf7ce0deb12e17cab9f3e35c539685e7a3ea3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Dynamo KV Router evaluates workers by adding their projected active decoding blocks to a weighted estimate of the new prefill blocks they would compute. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/router.md)
- The KvIndexer tracks cached blocks across workers in a prefix tree built from KV events reported by those workers. [Primary source](https://docs.nvidia.com/dynamo/v-0-7-0/components/router.md)
