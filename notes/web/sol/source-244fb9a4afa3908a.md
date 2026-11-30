---
type: document
title: "Web search | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/tools-web-search?api-mode=responses
description: Findings from the retrieved public document.
source_sha256: 7d36104bbeaa0e517a70ff3830f3ec5d07cc4c0ac60b861cefabb55773480d7b
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- When web search is enabled in the Responses API, the model decides whether to search based on the prompt. [Primary source](https://developers.openai.com/api/docs/guides/tools-web-search?api-mode=responses)
- Responses that use web search include inline citations by default. [Primary source](https://developers.openai.com/api/docs/guides/tools-web-search?api-mode=responses)

## Extracted text segment 2

- The search_context_size setting controls how much web search context the model receives before generating a response. [Primary source](https://developers.openai.com/api/docs/guides/tools-web-search?api-mode=responses)
- The sources field lists every URL the model consulted while forming its response. [Primary source](https://developers.openai.com/api/docs/guides/tools-web-search?api-mode=responses)

## Extracted text segment 3

- The web search tool can return images and standard text results in the same response. [Primary source](https://developers.openai.com/api/docs/guides/tools-web-search?api-mode=responses)
- The web search tool can refine results geographically using an approximate location specified by country, city, region, or time zone. [Primary source](https://developers.openai.com/api/docs/guides/tools-web-search?api-mode=responses)

## Extracted text segment 4

- The Responses API web search tool can use cached or indexed results exclusively when live access is disabled. [Primary source](https://developers.openai.com/api/docs/guides/tools-web-search?api-mode=responses)
- The source states that the Responses API web search context is capped at 128k tokens, including when the underlying model has a larger context window. [Primary source](https://developers.openai.com/api/docs/guides/tools-web-search?api-mode=responses)
