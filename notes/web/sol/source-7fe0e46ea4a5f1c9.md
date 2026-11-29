---
type: document
title: "Creating a content generation batch"
resource: https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1
description: Findings from the retrieved public document.
source_sha256: e15016d1ce158480e97378b9a1033d60cc6714e4572af6eec03a2e8897461666
reading_scope: Full extracted publisher body
reviewed_chunks: 12
---

## Extracted text segment 1

- The Gemini API queues multiple content generation requests for batch processing. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- When batch responses are written to a file, they follow the order of the input requests. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 2

- The API documentation gives 1.0 frames per second as the default video frame rate. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- Each response candidate can have at most one safety rating per harm category. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 3

- Grounding support uses indices into the grounding chunk array to link a claim to its citations. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- A grounding segment’s start and end offsets are measured in bytes from the beginning of its content part. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 4

- The prompt token count includes tokens from cached content when a cache is specified. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- A GenerateContentBatch resource represents a group of GenerateContent requests. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 5

- The client can match a function response to its original call using the optional call identifier. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- A function response can contain an ordered sequence of parts with different MIME types. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 6

- Video metadata can specify the frame rate of the video sent to the model. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- For a successful code execution, the optional output field contains standard output. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 7

- The responseJsonSchema field describes a function's output using JSON Schema. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- The server-side tool invocation setting adds tool calls and their responses to the API response. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 8

- The API stops generation at the first occurrence of a configured stop sequence and omits that sequence from the response. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- Batch responses written to a JSONL file appear in the same order as the input requests. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 9

- A single message consists of ordered parts that can have different MIME types. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- The reported reason for finishing indicates why the model stopped generating tokens. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 10

- The API populates finishMessage when a finish reason is set to explain why the model stopped generating tokens. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- The API documents a maximum of one safety rating per category for each response candidate. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 11

- The client fills the tool response field with the result of executing the corresponding tool call. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- Grounding support segments use zero-based byte offsets with an inclusive start and an exclusive end. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)

## Extracted text segment 12

- The response reports at most one prompt safety rating per harm category. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
- The prompt token count includes cached content when caching is configured for the request. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md?api-version=v1)
