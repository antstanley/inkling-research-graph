---
type: document
title: "Migrate to the Google GenAI SDK"
resource: https://aistudio.google.com/docs/migrate.md
description: Findings from the retrieved public document.
source_sha256: b7c40862ea1d2eb8a10030a12b883ddc380764694626e114ca3dbf4129c5b5fa
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The migration guide uses before-and-after code examples to help developers switch from legacy libraries to the Google GenAI SDK. [Primary source](https://aistudio.google.com/docs/migrate.md)
- The Google GenAI SDK exposes model, chat, file, and tuning services through a central client object. [Primary source](https://aistudio.google.com/docs/migrate.md)

## Extracted text segment 2

- The new Python SDK automatically converts PIL Image objects passed to content generation. [Primary source](https://aistudio.google.com/docs/migrate.md)
- The new Python SDK accepts configuration as either a dictionary or a Config class from google.genai.types. [Primary source](https://aistudio.google.com/docs/migrate.md)

## Extracted text segment 3

- The code execution tool lets the model write and run Python code, then return the result. [Primary source](https://aistudio.google.com/docs/migrate.md)
- The Python SDK lets developers constrain a JSON response to a specified structure by supplying a response schema and setting the response MIME type to application/json. [Primary source](https://aistudio.google.com/docs/migrate.md)

## Extracted text segment 4

- The Python SDK can convert a JSON response into an instance of the Pydantic class supplied as its response schema. [Primary source](https://aistudio.google.com/docs/migrate.md)
- The guide describes context caching as a way to reuse input tokens across model calls and reduce cost. [Primary source](https://aistudio.google.com/docs/migrate.md)

## Extracted text segment 5

- The JavaScript example uses a dedicated method to count prompt tokens before generating a response. [Primary source](https://aistudio.google.com/docs/migrate.md)
- The JavaScript example shows that response metadata reports separate input and output token counts. [Primary source](https://aistudio.google.com/docs/migrate.md)
