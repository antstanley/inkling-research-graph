---
type: document
title: "Kimi K2.7"
resource: https://docs.skyrl.ai/docs/models/kimi
description: Findings from the retrieved public document.
source_sha256: d18b167e254bf7db0179fadbf105ed9c1437e4b1e89c76a97020be5b5e26dc2f
reading_scope: Extracted publisher prose
---

- The recipe uses DAPO-style GRPO, LoRA, and fake INT4 quantization-aware training to train Kimi-K2.7-Code at a reported 262,144-token context on two nodes with eight B300 GPUs each. [Primary source](https://docs.skyrl.ai/docs/models/kimi)
- Fake INT4 quantization maps the trainer’s frozen expert computations to the serving engine’s INT4 grid during the forward pass. The source reports bit-exact agreement for those experts. [Primary source](https://docs.skyrl.ai/docs/models/kimi)
- The recipe supports text-only LoRA training with INT4 QAT checkpoints. The source reports end-to-end testing only on Kimi-K2.7-Code. [Primary source](https://docs.skyrl.ai/docs/models/kimi)
