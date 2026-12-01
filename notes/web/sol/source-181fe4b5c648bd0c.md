---
type: document
title: "GitHub - EleutherAI/lm-evaluation-harness: A framework for few-shot evaluation of language models. · GitHub"
resource: https://github.com/EleutherAI/lm-evaluation-harness
description: Findings from the retrieved public document.
source_sha256: e98a786f7af763ef7149ca6866e53a7acbb58e8754083ea4d25cacc153881f2a
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- LM Evaluation Harness provides a common framework for testing generative language models across many evaluation tasks. [Primary source](https://github.com/EleutherAI/lm-evaluation-harness)
- The base installation includes the core evaluation framework, and users install model backends separately as optional extras. [Primary source](https://github.com/EleutherAI/lm-evaluation-harness)

## Extracted text segment 2

- The evaluation harness can load predefined steering vectors from a PyTorch file when evaluating a Hugging Face Transformers model. [Primary source](https://github.com/EleutherAI/lm-evaluation-harness)
- The Megatron-LM backend can evaluate Megatron-LM checkpoints directly in their original format. [Primary source](https://github.com/EleutherAI/lm-evaluation-harness)

## Extracted text segment 3

- The evaluation harness supports models hosted on local inference servers that implement the OpenAI Completions or ChatCompletions API. [Primary source](https://github.com/EleutherAI/lm-evaluation-harness)
- The evaluation harness can cache results so a resumed run for the same model and task can skip samples it already evaluated. [Primary source](https://github.com/EleutherAI/lm-evaluation-harness)

## Extracted text segment 4

- The harness prioritizes evaluation procedures widely agreed on by LLM trainers over official implementations and conventions among LLM evaluators. [Primary source](https://github.com/EleutherAI/lm-evaluation-harness)
- The harness offers optional dependency bundles for specific model backends, including vLLM and ONNX Runtime. [Primary source](https://github.com/EleutherAI/lm-evaluation-harness)
