---
type: document
title: "Writing Python Workers in Dynamo"
resource: https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-python-workers.md
description: Findings from the retrieved public document.
source_sha256: 423abd8255bd3140861381bc8031574ab02d77abad94bf16f2ac0614f3dc2ea9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's frontend can use a backend's published token budget to reject over-limit requests with HTTP 400 before streaming begins. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-python-workers.md)
- During worker shutdown, Dynamo can resume an incomplete response on another available worker when request migration is enabled. [Primary source](https://docs.nvidia.com/dynamo/dev/advanced-customizations/writing-custom-backends/writing-python-workers.md)
