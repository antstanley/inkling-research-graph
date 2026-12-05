---
type: document
title: "Request Migration"
resource: https://docs.nvidia.com/dynamo/v1.1.1/user-guides/fault-tolerance/request-migration.md
description: Findings from the retrieved public document.
source_sha256: cc96a0e9ab8a70c74bd5d6f96ea26c2ed41f76e2b8e987568c91edec32e84a8d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- After a mid-stream worker failure, Dynamo sends the original prompt and previously generated tokens to a replacement worker so it can resume generation. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/fault-tolerance/request-migration.md)
- Dynamo stops tracking tokens and disables migration for a request once the combined prompt and generated token count exceeds the configured sequence length limit. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/user-guides/fault-tolerance/request-migration.md)
