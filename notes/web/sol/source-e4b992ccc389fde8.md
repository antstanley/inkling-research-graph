---
type: document
title: "Graders | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/graders
description: Findings from the retrieved public document.
source_sha256: 19e223183a29bf22c8f4ce0ded17ddeee4bea6ff2533093b5f70c9f663ad66a8
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The guide describes graders that compare model-generated answers with reference answers and assign scores from 0 to 1, allowing partial credit. [Primary source](https://developers.openai.com/api/docs/guides/graders)
- Some graders use templates to reuse one configuration across evaluation examples, drawing variables from the input data or model output. [Primary source](https://developers.openai.com/api/docs/guides/graders)

## Extracted text segment 2

- The Python example scores a model response against a reference answer using RapidFuzz’s weighted similarity ratio divided by 100. [Primary source](https://developers.openai.com/api/docs/guides/graders)
- The source states that grader execution is capped at two minutes. [Primary source](https://developers.openai.com/api/docs/guides/graders)
