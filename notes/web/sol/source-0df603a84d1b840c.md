---
type: document
title: "Overall Architecture"
resource: https://docs.nvidia.com/dynamo/v1.1.1/design-docs/overall-architecture.md
description: Findings from the retrieved public document.
source_sha256: f5a85059e24b8d605c3f655c14d70b697a0b5d935abc0b40442382198234f585
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo separates prefill and decode so each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/overall-architecture.md)
- Dynamo routes inference requests using worker load and overlap with cached KV state. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/design-docs/overall-architecture.md)
