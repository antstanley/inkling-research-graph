---
type: document
title: "GitHub - NVIDIA/kvpress: LLM KV cache compression made easy · GitHub"
resource: https://github.com/NVIDIA/kvpress
description: Findings from the retrieved public document.
source_sha256: cde16911bed5cefb354874115c9687ca7a34d07948e79e15ed6cd47ee63b69a9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- KVPress implements and benchmarks multiple KV cache compression methods to help researchers and developers build new methods. [Primary source](https://github.com/NVIDIA/kvpress)
- KVPress compresses the KV cache during prefill by default and offers experimental support for periodic compression during token generation. [Primary source](https://github.com/NVIDIA/kvpress)

## Extracted text segment 2

- PrefillDecodingPress lets the text-generation pipeline use separate cache compression strategies for prefilling and decoding. [Primary source](https://github.com/NVIDIA/kvpress)
- The decoding-only example configures DecodingPress to compress the cache every 10 decoding steps toward a target of 512 tokens. [Primary source](https://github.com/NVIDIA/kvpress)
