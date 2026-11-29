---
type: document
title: "Function calling | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/function-calling
description: Findings from the retrieved public document.
source_sha256: b7fa6b628bb5c349773352089e957134c74a143727724cd98c3cf0e50d3bee08
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- Function calling lets OpenAI models interact with external systems and use data beyond their training data. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- In the tool-calling flow, the application runs the requested tool and sends its output to the model in a follow-up request. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)

## Extracted text segment 2

- The horoscope function takes an astrological sign and returns an example horoscope for that sign. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- The TypeScript example adds the horoscope result and its matching call ID to the input for a second model request. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)

## Extracted text segment 3

- API function definitions use JSON Schema to specify the arguments a function accepts. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- Tool search lets the model find relevant tools and load them into context during an interaction. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)

## Extracted text segment 4

- Callable function definitions use part of the model’s context window and are charged as input tokens. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- Tool search lets an application load deferred tools on demand. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)

## Extracted text segment 5

- Function output typically takes the form of a string, and the caller can choose its format. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- The application can send function results back to the model so it can generate a final response. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)

## Extracted text segment 6

- Strict mode uses structured outputs to make function calls conform to the declared function schema. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- Streaming function calls lets applications display argument values as the model generates them. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)

## Extracted text segment 7

- Streaming lets an application show function arguments as the model generates them. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- The source enables function-call streaming with the stream option and receives a sequence of event objects. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)

## Extracted text segment 8

- The response stream emits a separate output-item-added event for each function call. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- The model can supply a custom tool with an arbitrary string as input. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)

## Extracted text segment 9

- A context-free grammar can constrain the text a model passes to a custom tool. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- The lexer matches terminals greedily before the parser applies grammar rules. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)

## Extracted text segment 10

- The timestamp example uses a regex grammar to constrain the custom tool input to a date and time format. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
- The source specifies that regex grammar patterns must fit on a single line. [Primary source](https://developers.openai.com/api/docs/guides/function-calling)
