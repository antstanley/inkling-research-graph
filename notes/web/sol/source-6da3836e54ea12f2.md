---
type: document
title: "tinker-cookbook/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md at main · thinking-machines-lab/tinker-cookbook · GitHub"
resource: https://github.com/thinking-machines-lab/tinker-cookbook/blob/main/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md
description: Findings from the retrieved public document.
source_sha256: cadd92c8f4cff3d80d59b8b6f2c3ee3b517161a685704c095edcf1504f720448
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The source reports a supervised fine-tuning sweep intended to guide the choice of learning rate and LoRA rank. [Primary source](https://github.com/thinking-machines-lab/tinker-cookbook/blob/main/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md)
- The source reports that 72 of the 80 runs classified as divergent used a learning rate of 0.003. [Primary source](https://github.com/thinking-machines-lab/tinker-cookbook/blob/main/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md)

## Extracted text segment 2

- The Qwen fine-tuning sweeps used negative log-likelihood on the held-out tulu3 test split as their evaluation metric. [Primary source](https://github.com/thinking-machines-lab/tinker-cookbook/blob/main/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md)
- The source reports that Qwen3-VL-235B-A22B-Instruct achieved its lowest test negative log-likelihood of 0.4610 at LoRA rank 4 and a learning rate of 0.0003. [Primary source](https://github.com/thinking-machines-lab/tinker-cookbook/blob/main/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md)

## Extracted text segment 3

- The LoRA sweeps used negative log-likelihood on the held-out tulu3 test split as the evaluation metric. [Primary source](https://github.com/thinking-machines-lab/tinker-cookbook/blob/main/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md)
- For Qwen3.5-397B-A17B, the source reports a lowest test negative log-likelihood of 0.4419 at LoRA rank 4 and a learning rate of 3e-04. [Primary source](https://github.com/thinking-machines-lab/tinker-cookbook/blob/main/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md)

## Extracted text segment 4

- The sweeps trained models on the tulu3 training split and evaluated them using negative log-likelihood on the held-out test split. [Primary source](https://github.com/thinking-machines-lab/tinker-cookbook/blob/main/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md)
- The source reports that Kimi-K2.5 achieved its lowest test negative log-likelihood of 0.4634 at LoRA rank 4 and a learning rate of 3e-04. [Primary source](https://github.com/thinking-machines-lab/tinker-cookbook/blob/main/tinker_cookbook/recipes/chat_sl/results/sft_sweep.md)
