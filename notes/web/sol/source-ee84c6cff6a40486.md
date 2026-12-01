---
type: document
title: "Configuration and Tuning"
resource: https://docs.nvidia.com/dynamo/v1.1.1/components/router/configuration-and-tuning.md
description: Findings from the retrieved public document.
source_sha256: 43cc0b2ee1a8dec88763b0088dc4dd6b8948e64ce71045401c2f10d28e574847
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- At the default temperature of zero, the router deterministically selects the worker with the lowest routing cost. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/configuration-and-tuning.md)
- By default, the router tracks KV cache block creation and deletion through events emitted by workers. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/router/configuration-and-tuning.md)
