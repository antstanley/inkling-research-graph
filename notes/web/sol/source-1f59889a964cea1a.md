---
type: document
title: "GitHub - openai/openai-java: The official Java library for the OpenAI API · GitHub"
resource: https://github.com/openai/openai-java
description: Findings from the retrieved public document.
source_sha256: c9abb952eb79d1b52a6531f24f8ab595195116bf5e327d93ee3367c246bcc961
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The OpenAI Java SDK lets Java applications call the OpenAI REST API. [Primary source](https://github.com/openai/openai-java)
- The framework-neutral SDK artifacts have a minimum Java version of 8. [Primary source](https://github.com/openai/openai-java)

## Extracted text segment 2

- The SDK lets callers process each response chunk as soon as it arrives. [Primary source](https://github.com/openai/openai-java)
- The SDK runs asynchronous streams on a dedicated cached thread pool for each client, keeping the calling thread unblocked. [Primary source](https://github.com/openai/openai-java)

## Extracted text segment 3

- The Java SDK accumulates streamed Chat Completions chunks before deserializing the combined JSON into instances of the specified Java class. [Primary source](https://github.com/openai/openai-java)
- By default, the Java SDK derives JSON schema properties from public fields and public getter methods. [Primary source](https://github.com/openai/openai-java)

## Extracted text segment 4

- The OpenAI Java SDK validates JSON schemas derived from function classes locally by default. [Primary source](https://github.com/openai/openai-java)
- The OpenAI Java SDK can verify a webhook signature and parse the payload into an event in a single call. [Primary source](https://github.com/openai/openai-java)

## Extracted text segment 5

- The Java SDK's autoPager method fetches additional pages on demand as callers iterate through results. [Primary source](https://github.com/openai/openai-java)
- The Java SDK runs OkHttp application interceptors in registration order for requests and in reverse order for responses. [Primary source](https://github.com/openai/openai-java)

## Extracted text segment 6

- The Java SDK defaults to two retries with a short exponential backoff between requests. [Primary source](https://github.com/openai/openai-java)
- The Java SDK gives per-request timeout settings precedence over client defaults. [Primary source](https://github.com/openai/openai-java)

## Extracted text segment 7

- The Java SDK's CustomRequests helper uses the existing client configuration to send relative-path requests to endpoints without a generated service method. [Primary source](https://github.com/openai/openai-java)
- The SDK uses JsonField to distinguish fields absent from an API response from fields explicitly set to null. [Primary source](https://github.com/openai/openai-java)
