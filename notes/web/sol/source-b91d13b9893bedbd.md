---
type: document
title: "SGLang Local Deployment Examples"
resource: https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/sg-lang.md
description: Findings from the retrieved public document.
source_sha256: c62bdd0c4fac6e41a75d31e17e6a49672fb2fdc93ab1ee33b510558058395951
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo's multimodal router uses text and media-derived cache keys to let requests with repeated images reuse cached work. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/sg-lang.md)
- Dynamo's disaggregated SGLang deployment assigns prefill and decode to separate workers so each stage can be scaled and tuned independently. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/sg-lang.md)

## Extracted text segment 2

- The three-worker multimodal configuration assigns vision encoding, language-model prefill, and decoding to separate workers and uses three GPUs by default. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/sg-lang.md)
- The LLaDA-style diffusion configuration generates text by iteratively refining its output and uses one GPU by default. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/cli-templates/sg-lang.md)
