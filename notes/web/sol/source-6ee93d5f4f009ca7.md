---
type: document
title: "Function Calling | Mistral documentation mistralM search menuLines darkmode search close chevronRight chevronRight chevronRight chevronRight chevronRight chevronRight chevronRight "
resource: https://docs.mistral.ai/inference/conversations/function-calling
description: Findings from the retrieved public document.
source_sha256: a0318c2195b5dd825b90b3721e51daaab3a1c4a1696253158350dfa54bd58ed2
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The guide demonstrates Mistral function calling with two tools that look up a transaction’s payment status or payment date. [Primary source](https://docs.mistral.ai/inference/conversations/function-calling)
- The developer’s application executes the function, and the model uses the returned result to answer the user. [Primary source](https://docs.mistral.ai/inference/conversations/function-calling)

## Extracted text segment 2

- The Mistral model generates arguments for the function it selects. [Primary source](https://docs.mistral.ai/inference/conversations/function-calling)
- The developer's application executes the functions requested by the model. [Primary source](https://docs.mistral.ai/inference/conversations/function-calling)

## Extracted text segment 3

- The payment example defines two tools that use a transaction ID to retrieve either the payment status or the payment date. [Primary source](https://docs.mistral.ai/inference/conversations/function-calling)
- The chat loop adds tool results to the conversation and sends it back to the model, repeating until the model returns a final answer. [Primary source](https://docs.mistral.ai/inference/conversations/function-calling)
