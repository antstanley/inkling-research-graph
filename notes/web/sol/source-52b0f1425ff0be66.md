---
type: document
title: "Quickstart | LMCache"
resource: https://docs.lmcache.ai/getting_started/quickstart.html
description: Findings from the retrieved public document.
source_sha256: 09b8f7a9725586d7f2dacf8b8612056b44545d4aa7e5d4aaac2ebe0e5bed99f2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- vLLM connects to LMCache through LMCacheMPConnector, allowing multiple engine instances to share a cache managed by a standalone service. [Primary source](https://docs.lmcache.ai/getting_started/quickstart.html)
- In the guide’s SGLang example, the second request retrieves the shared, chunk-aligned prefix from LMCache after SGLang’s local radix cache is cleared. [Primary source](https://docs.lmcache.ai/getting_started/quickstart.html)
