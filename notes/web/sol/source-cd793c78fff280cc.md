---
type: document
title: "DRY: A modern repetition penalty that reliably prevents looping by p-e-w · Pull Request #5677 · oobabooga/textgen · GitHub"
resource: https://github.com/oobabooga/textgen/pull/5677
description: Findings from the retrieved public document.
source_sha256: b729a62472a547ec1dbf81538fab9477d7a01345e5be7568ca52320f3b715e5c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- DRY discourages verbatim repetition by penalizing candidate tokens that would extend the current suffix into a sequence seen earlier in the input. [Primary source](https://github.com/oobabooga/textgen/pull/5677)
- DRY uses configurable sequence breakers to stop matches from spanning designated tokens, such as separators in chat templates. [Primary source](https://github.com/oobabooga/textgen/pull/5677)

## Extracted text segment 2

- A commenter reports that blocking repeated n-grams in long chats caused the model to generate misspelled variants of repeated text. [Primary source](https://github.com/oobabooga/textgen/pull/5677)
- A contributor measured 4.99 tokens per second with DRY and 4.98 without it on a development machine running Mixtral Q5_K_M with an 8192-token context window. [Primary source](https://github.com/oobabooga/textgen/pull/5677)
