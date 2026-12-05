---
type: document
title: "Custom Backend Overview"
resource: https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/overview.md
description: Findings from the retrieved public document.
source_sha256: 29bbc7be80c567368c606110412de3058a1c3973a9dcc5acdbe4eeb812e9ac5f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo’s preferred unified backend interface gives new Python and Rust engines a shared lifecycle that includes streaming, cancellation, and cleanup. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/overview.md)
- Dynamo uses KV events to track which workers hold each prefix for KV-aware routing. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/overview.md)
