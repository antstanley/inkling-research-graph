---
type: document
title: "Creating a content generation batch"
resource: https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md
description: Findings from the retrieved public document.
source_sha256: 1cea9109e9a5ed5ce5132118c410f277ca1cc92a85ffee6914b534f0fb62fd79
reading_scope: Full extracted publisher body
reviewed_chunks: 17
---

## Extracted text segment 1

- The Gemini API queues GenerateContent requests for processing as a batch. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- File-based batch output uses JSONL with one response per line. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 2

- The scheduling field controls when responses from non-blocking function calls are handled in the conversation. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- Spreadsheet metadata uses A1 notation to specify which cells to extract. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 3

- The CONTINUATION finish reason indicates that generation hit the per-request token limit and can resume in a subsequent request. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- The documentation specifies that each response candidate can have at most one safety rating per category. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 4

- Static video processing extracts frames at a fixed rate and places every extracted frame in the model’s context. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- Audio metadata measures the segment’s start and end offsets from the beginning of the audio stream. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 5

- In streamed responses, citation indices refer to grounding chunks across the entire stream. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- Grounding support segments use byte offsets within a content part, with an exclusive end offset. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 6

- The batch API exposes the model version that generated the response as an output-only field. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- A false value in the done field indicates that the batch operation is still running. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 7

- The API’s static video processing mode extracts frames at a fixed rate and includes every extracted frame in the model context. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- The spreadsheet metadata lets callers select a cell range for extraction using A1 notation. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 8

- A message contains an ordered sequence of parts that can have different MIME types. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- Spreadsheet metadata uses A1 notation to specify the cell range to extract. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 9

- The client fills the tool-response field with the result of the corresponding server-side tool call. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- When spreadsheet metadata is set and no content layers are specified, the response defaults to spreadsheet data and formulas. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 10

- The responseJsonSchema field describes a function’s output using JSON Schema. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- The timeRangeFilter field narrows search results to a specified time interval. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 11

- The API caps the length of each response candidate using a configurable token limit whose default varies by model. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- The API chooses a random seed for decoding when the request leaves the seed unset. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 12

- Custom vocabulary can help speech recognition identify terms such as product names, proper nouns, and jargon. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- Batch response files use JSONL, with one response on each line and responses in the original request order. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 13

- Spreadsheet metadata can specify the cell range to extract using A1 notation. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- Audio transcripts include word-level transcription and timing details when word timestamps are enabled. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 14

- Optional speech metadata controls how text is synthesized, including the speaker identity and speaking style. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- The API provides at most one safety rating per category for each response candidate. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 15

- Spreadsheet extraction defaults to the full occupied area of the sheet when no cell range is specified. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- The audio start offset is measured from the beginning of the audio stream. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 16

- Word-level transcripts and timing details are available when word_timestamp is enabled. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- In streaming responses, each update includes only grounding chunks that earlier updates did not include. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)

## Extracted text segment 17

- The batch API reports which input modalities it processed for tool-use requests. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
- The batch API processes batches with higher priority values before those with lower priority values. [Primary source](https://aistudio.google.com/api-reference/batch-api/batch-generate-content.md)
