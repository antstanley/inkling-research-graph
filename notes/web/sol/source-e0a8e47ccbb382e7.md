---
type: document
title: "LMCache supports gpt-oss (20B/120B) on Day 1 – LMCache Blog"
resource: https://blog.lmcache.ai/en/2025/08/05/lmcache-supports-gpt-oss-20b-120b-on-day-1/
description: Findings from the retrieved public document.
source_sha256: a76867222ad0f266a0f8f7fe1624ce736ae1d00550c17b11563e24f68de9d85e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LMCache offloads the KV cache to CPU memory so vLLM can reuse cached data for more prefixes. [Primary source](https://blog.lmcache.ai/en/2025/08/05/lmcache-supports-gpt-oss-20b-120b-on-day-1/)
- In the warmed-cache benchmark, the source reports that adding LMCache to vLLM reduced average time to first token from 1.20 to 0.39 seconds and total query completion time from 15.70 to 7.73 seconds. [Primary source](https://blog.lmcache.ai/en/2025/08/05/lmcache-supports-gpt-oss-20b-120b-on-day-1/)
