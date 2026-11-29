---
type: document
title: "pre-processed kv cartridges & sparse paging"
resource: https://eriskii.net/research/inkling-ikv/llms.txt
description: Findings from the retrieved public document.
source_sha256: 2f4e5c163cf3ca7f158efc4defddb1462f4ca2d65d3efc4f554b702ad413f12a
reading_scope: Selected publisher passages
---

- Inkling 2 Mini’s .ikv files store precomputed KV caches so coding agents can skip repeated prefill when reading repository files. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
- Sparse paging selects the most relevant distant KV pages for full attention on each output token, while representing the remaining cold pages with summary centroids. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
- In a Rust coding benchmark, the source reported that .ikv ingested the same three files totaling 46.4k tokens in 1.76 seconds versus 94.57 seconds for sparse raw prefill. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
