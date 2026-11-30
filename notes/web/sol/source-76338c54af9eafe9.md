---
type: document
title: "Configuration and Tuning"
resource: https://docs.nvidia.com/dynamo/v1.0.2/components/router/configuration-and-tuning.md
description: Findings from the retrieved public document.
source_sha256: ef08219957bb955150790f7deef5639417bad58e6484c4f5453893431895327b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- By default, the Dynamo router uses KV events to track when workers create and delete cache blocks. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/configuration-and-tuning.md)
- Sticky session routing sends subsequent requests with the same session ID to the pinned worker and skips KV overlap scoring. [Primary source](https://docs.nvidia.com/dynamo/v1.0.2/components/router/configuration-and-tuning.md)
