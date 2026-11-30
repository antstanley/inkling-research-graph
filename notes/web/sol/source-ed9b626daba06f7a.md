---
type: document
title: "Request Migration"
resource: https://docs.nvidia.com/dynamo/v1.0.0/user-guides/fault-tolerance/request-migration.md
description: Findings from the retrieved public document.
source_sha256: 11a93f52ddd5672173a89f574f7538a44e4eccde9a386c26485e1d200e429a47
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo resumes interrupted text generation on another worker using the original prompt tokens and the tokens already generated. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/fault-tolerance/request-migration.md)
- Dynamo sets the per-request migration limit at the frontend, where it applies to every model that frontend serves. [Primary source](https://docs.nvidia.com/dynamo/v1.0.0/user-guides/fault-tolerance/request-migration.md)
