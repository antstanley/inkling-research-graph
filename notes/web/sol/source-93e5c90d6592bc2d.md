---
type: document
title: "GitHub - S-LoRA/S-LoRA: S-LoRA: Serving Thousands of Concurrent LoRA Adapters · GitHub"
resource: https://github.com/S-LoRA/S-LoRA
description: Findings from the retrieved public document.
source_sha256: c37eabff2bc803d5e248444dd8772e617c5f3b65aae9fa63ace33de0f19b66bf
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- S-LoRA uses a shared GPU memory pool for adapter weights of different ranks and KV cache tensors of varying sequence lengths to reduce fragmentation. [Primary source](https://github.com/S-LoRA/S-LoRA)
- The authors report that S-LoRA achieved up to four times the throughput of baselines based on HuggingFace PEFT and vLLM. [Primary source](https://github.com/S-LoRA/S-LoRA)
