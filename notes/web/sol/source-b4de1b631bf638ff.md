---
type: document
title: "Webhooks"
resource: https://aistudio.google.com/docs/webhooks.md
description: Findings from the retrieved public document.
source_sha256: caf742bad62daa2c3436f188bed2b681a4808a06606545ec6c45da76e5323ba0
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Gemini API webhooks notify a server in real time when asynchronous or long-running operations finish. [Primary source](https://aistudio.google.com/docs/webhooks.md)
- A dynamic webhook lets an individual job request override the webhook destination. [Primary source](https://aistudio.google.com/docs/webhooks.md)

## Extracted text segment 2

- The Gemini API documentation says failed webhook deliveries are retried for 24 hours with exponential backoff. [Primary source](https://aistudio.google.com/docs/webhooks.md)
- Gemini dynamic webhooks associate an endpoint with a specific request configuration and use asymmetric signatures backed by JWKS. [Primary source](https://aistudio.google.com/docs/webhooks.md)

## Extracted text segment 3

- Dynamic Gemini webhook requests carry a JWT signature that listeners verify using Google's public keys. [Primary source](https://aistudio.google.com/docs/webhooks.md)
- Gemini webhook deliveries contain a status snapshot and references to results. [Primary source](https://aistudio.google.com/docs/webhooks.md)

## Extracted text segment 4

- The source recommends validating webhook timestamps server-side and rejecting payloads older than five minutes to mitigate replay attacks. [Primary source](https://aistudio.google.com/docs/webhooks.md)
- The source recommends acknowledging webhooks as soon as their signatures are verified and queuing payload parsing for asynchronous processing. [Primary source](https://aistudio.google.com/docs/webhooks.md)
