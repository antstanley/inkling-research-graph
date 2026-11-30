---
type: document
title: "File inputs | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/file-inputs?api-mode=responses
description: Findings from the retrieved public document.
source_sha256: fcb7a38a0336972c07969038218f3ba64b3ab7cf28d0bc922f7266ce03ed39af
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- For PDF inputs, the Responses API sends extracted text and rendered page images to models that accept image inputs. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs?api-mode=responses)
- The documentation says the Responses API processes at most 1,000 rows from the start of each spreadsheet sheet. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs?api-mode=responses)

## Extracted text segment 2

- The examples show how to include a PDF directly in a request by Base64-encoding its contents. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs?api-mode=responses)
- The uploaded-file examples pair a PDF reference with a text question asking which dragon appears first in the book. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs?api-mode=responses)

## Extracted text segment 3

- PDF parsing adds both extracted text and page images to the model context, which can increase token usage. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs?api-mode=responses)
- The source specifies a 50 MB combined limit for all files in a single request. [Primary source](https://developers.openai.com/api/docs/guides/file-inputs?api-mode=responses)
