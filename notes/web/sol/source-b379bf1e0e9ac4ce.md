---
type: document
title: "Fine tuning for function calling"
resource: https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling
description: Findings from the retrieved public document.
source_sha256: ac13de58347949315e3e152c180f9ffdd4bf78b86679cf92007e414d9a6f83f5
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The notebook explains how to fine-tune a model to improve the accuracy and reliability of function calling. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)
- The notebook evaluates function selection by comparing the function name returned for each prompt with the expected function name. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)

## Extracted text segment 2

- The source reports that gpt-3.5-turbo selected the expected function for all ten straightforward drone prompts. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)
- The source reports that gpt-3.5-turbo correctly rejected six of ten challenging requests that the evaluated drone functions could not handle. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)

## Extracted text segment 3

- The source prepares examples for fine-tuning a model on function calling. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)
- The drone training examples include natural-language requests to record video for a specified duration. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)

## Extracted text segment 4

- The source used GPT-4o to generate examples of requests that were close to supported functions but should trigger rejection. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)
- The source combined the original training examples and the rejection examples in a single fine-tuning dataset. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)

## Extracted text segment 5

- The evaluation used prompts that the drone assistant was expected to reject automatically. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)
- The source reports that the fine-tuned model rejected all 10 prompts, while the base model rejected 6 of 10. [Primary source](https://developers.openai.com/cookbook/examples/fine_tuning_for_function_calling)
