---
type: document
title: "pre-processed kv cartridges & sparse paging"
resource: https://eriskii.net/research/inkling-ikv/llms.txt
description: Findings from the retrieved public document.
source_sha256: 2f4e5c163cf3ca7f158efc4defddb1462f4ca2d65d3efc4f554b702ad413f12a
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Inkling 2 Mini precomputes file KV caches so coding agents can reuse them across sessions and avoid repeating prefill. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
- Inkling 2 Mini’s saved global KV blocks are position-independent, allowing reuse at different offsets. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
- On a 33,500-token source file, the authors report that a mid-file slice ran 3.04× faster with the dense cache path. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)

## Extracted text segment 2

- Inkling uses KV-cache compression and SSD tiering to reduce RAM use for long contexts. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
- Sparse paging rescans page sketches for every generated token and applies full-detail attention to a fixed budget of 8,192 tokens from distant pages. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
- At a 256k-token context, the report estimates that sparse attention processes about 11,200 KV slots per output token, compared with 262,144 for dense attention. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)

## Extracted text segment 3

- The source describes two stress tests designed to check whether sparse paging preserves access to distant facts: a 25-task multi-hop evaluation and needle retrieval at 1 million and 10 million tokens. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
- The source reports that sparse paging with chain-of-thought reasoning solved all 25 tasks while pruning 87.8%–90.8% of distant pages at each step. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
- At 10 million tokens, the source reports that the scanner ranked the needle page first at all three tested depths, while the model achieved zero exact matches in three trials. [Primary source](https://eriskii.net/research/inkling-ikv/llms.txt)
