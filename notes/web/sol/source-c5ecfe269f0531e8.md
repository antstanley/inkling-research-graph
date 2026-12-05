---
type: document
title: "Running SGLang with Dynamo"
resource: https://docs.nvidia.com/dynamo/v-0-8-1/components/backends/sg-lang.md
description: Findings from the retrieved public document.
source_sha256: 497bb937d64626b05bfd3496ec7939ad9cd611f33158c5ce7cd70980c258eb71
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo runs SGLang engines in its distributed runtime and supports disaggregated serving and KV-aware routing. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/backends/sg-lang.md)
- Dynamo cancels a user-aborted request across workers so they can free compute for other requests. In disaggregated mode, SGLang supports cancellation during decoding, with remote prefill as an exception. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-1/components/backends/sg-lang.md)
