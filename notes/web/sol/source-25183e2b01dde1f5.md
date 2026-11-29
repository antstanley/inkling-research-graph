---
type: document
title: "Computer use | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use
description: Findings from the retrieved public document.
source_sha256: b6eddc5143cff2c22e70085d0df0fc939ea3be5b961a3ed9361e1077d590b858
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- The Agents API runs computer-use browser sessions on infrastructure hosted by OpenAI. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)
- The hosted browser requires user approval for each new website origin, including origins that serve public pages. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)

## Extracted text segment 2

- The source says HTTP 202 confirms acceptance of an approval decision while browser navigation may still be in progress. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)
- The examples retain screenshots from the event stream because retrieved session history may omit the image bytes. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)

## Extracted text segment 3

- The API represents browser operations as computer_use_call items in session output. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)
- The API excludes screenshots from its output by default while allowing the agent to observe them. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)

## Extracted text segment 4

- Browser sign-in can span multiple requests, with method selection followed by separate requests for an email address and a verification code. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)
- The browser authentication flow keeps submitted sign-in values out of the model input and omits them from authentication response items in session history. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)

## Extracted text segment 5

- The authentication handler asks the user to verify the sign-in destination and cancels unless the user confirms. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)
- The example uses subsequent session events to determine whether sign-in succeeded after the approval response was accepted. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)

## Extracted text segment 6

- The Ruby approval handler defaults to denying browser access when the user submits a blank origin decision. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)
- The example asks the agent to read issues from a private GitHub repository. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)

## Extracted text segment 7

- The browser example asks the agent to report the title and URL of the open GitHub issue that was updated most recently. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)
- Session history records accepted sign-in actions while omitting the credential values users submit. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)

## Extracted text segment 8

- The documentation states that authentication requests expire after five minutes. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)
- The hosted environment’s network configuration governs outbound access for both the browser and code running in the environment. [Primary source](https://developers.openai.com/api/docs/guides/agents-api/tools/computer-use)
