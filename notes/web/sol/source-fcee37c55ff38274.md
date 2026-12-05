---
type: document
title: "Prompt engineering | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/prompt-engineering
description: Findings from the retrieved public document.
source_sha256: 4d4aef1a5f6a8c120f1ba989ddc7634943fc00fbe319b9540dd762fc5faadb90
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Some official OpenAI SDKs provide an output_text property that combines all text outputs from a model response into one string. [Primary source](https://developers.openai.com/api/docs/guides/prompt-engineering)
- In the Responses API, the instructions parameter can define tone and goals, and its instructions take precedence over user messages. [Primary source](https://developers.openai.com/api/docs/guides/prompt-engineering)

## Extracted text segment 2

- The source explains that models give developer messages higher priority than user messages. [Primary source](https://developers.openai.com/api/docs/guides/prompt-engineering)
- The source says the initial developer message remains in the conversation when responses are chained using previous_response_id. [Primary source](https://developers.openai.com/api/docs/guides/prompt-engineering)

## Extracted text segment 3

- The source explains that placing reusable instructions, examples, and reference material before changing user input keeps the shared prompt prefix eligible for caching. [Primary source](https://developers.openai.com/api/docs/guides/prompt-engineering)
- The source describes few-shot learning as guiding a model on a new task by including a small set of paired inputs and outputs in the prompt. [Primary source](https://developers.openai.com/api/docs/guides/prompt-engineering)

## Extracted text segment 4

- The guide says reasoning models generally do better with high-level guidance and GPT models benefit from precise instructions. [Primary source](https://developers.openai.com/api/docs/guides/prompt-engineering)
- Structured Outputs constrains the JSON a model produces to conform to a specified schema. [Primary source](https://developers.openai.com/api/docs/guides/prompt-engineering)
