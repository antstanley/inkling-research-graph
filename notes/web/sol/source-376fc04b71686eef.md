---
type: document
title: "dynamo.frontend"
resource: https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md
description: Findings from the retrieved public document.
source_sha256: 9364c1ec11b0a3c4afb42bc512289f3a65fbe1a5d64cfe43745df36cafe5c882
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The Dynamo frontend API reference lists 18 public classes and 62 public functions. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)
- PromptLogprobsAccumulator preserves requested prompt log probabilities during buffered chat postprocessing. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)

## Extracted text segment 2

- SglangProcessor's generator is the main entry point for preprocessing, routing, and post-processing chat requests. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)
- SglangStreamingPostProcessor counts generated token IDs after a local stop string and retains the token that completes the stop string. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)

## Extracted text segment 3

- Dynamo uses the OpenAI chat response_format field to build guided decoding constraints. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)
- Dynamo converts OpenAI tool dictionaries into SGLang Tool objects. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)

## Extracted text segment 4

- Dynamo preprocesses chat requests through SGLang's tokenizer and parser APIs. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)
- SGLang chat request preprocessing determines whether to force reasoning for each request from the chat template default, the configured parser, and the request's thinking controls. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)

## Extracted text segment 5

- The frontend checks regex compatibility using the installed XGrammar version shipped with the vLLM or SGLang backend. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)
- The usage metadata updater preserves previously reported prompt and cache details when backend reports omit them. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/api/python/frontend.md)
