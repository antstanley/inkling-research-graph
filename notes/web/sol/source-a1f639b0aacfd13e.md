---
type: document
title: "Overall Architecture"
resource: https://docs.nvidia.com/dynamo/v1.0.2/design-docs/overall-architecture.md
description: Findings from the retrieved public document.
source_sha256: 1db6d7f5958fd41e359347f31ba061d84da26198484bf0da67a5c9d253c59518
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo separates prefill and decoding so that each phase can scale independently. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/overall-architecture.md)
- Dynamo selects workers based on their load and how much of the request's key-value state they already have cached. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/design-docs/overall-architecture.md)
