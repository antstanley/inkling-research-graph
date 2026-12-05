---
type: document
title: "File inputs | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/file-inputs
description: Findings from the retrieved public document.
source_sha256: fcb7a38a0336972c07969038218f3ba64b3ab7cf28d0bc922f7266ce03ed39af
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- For PDF inputs, the Responses API extracts text and page images and sends both to models that accept image inputs. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs)
- The documentation says the Responses API parses up to 1,000 rows from the start of each spreadsheet sheet. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs)

## Extracted text segment 2

- The source shows how to send a PDF as Base64-encoded file data in an API request. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs)
- The Java Chat Completions example includes a PDF and a text prompt in the same user message. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs)

## Extracted text segment 3

- PDF parsing adds both extracted text and page images to the model context, which can increase token usage. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs)
- The documentation sets a 50 MB combined file size limit per request. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs)
