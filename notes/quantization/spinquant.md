---
type: Research Paper
title: "SpinQuant: LLM Quantization with Learned Rotations"
resource: https://arxiv.org/abs/2405.16406
description: "SpinQuant learns the rotations applied before quantization."
sources:
  - id: paper
    resource: https://arxiv.org/html/2405.16406
---

# SpinQuant

SpinQuant learns the rotations applied before quantization. Several rotations can give the same full-precision outputs, yet the authors found differences of up to 13 points between randomly chosen rotations after quantization. Optimizing the rotations reduced the zero-shot reasoning gap against full precision to 2.9 points for four-bit Llama 2-7B in their experiments. Applying this method to another architecture would require choosing and optimizing compatible rotations.[^paper]

[^paper]: [Primary paper](https://arxiv.org/html/2405.16406).
