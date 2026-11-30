---
type: document
title: "Telephony and SIP | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/voice-sip
description: Findings from the retrieved public document.
source_sha256: 2c0454dac38ffe8a61665f31c0b8fd38be14296f64f43e51d23b4430052a5461
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- GPT-Live uses TLS for SIP signaling and requires SRTP for call audio. [Primary source](https://developers.openai.com/api/docs/guides/voice-sip)
- The guide states that an outbound call’s sideband connection replays the preceding three seconds of events when the backend attaches. [Primary source](https://developers.openai.com/api/docs/guides/voice-sip)

## Extracted text segment 2

- The Realtime API uses a SIP trunking provider to carry phone calls as IP traffic. [Primary source](https://developers.openai.com/api/docs/guides/voice-sip)
- Realtime SIP calls carry signaling and media over separate network paths. [Primary source](https://developers.openai.com/api/docs/guides/voice-sip)

## Extracted text segment 3

- The Go webhook handler allows a later delivery to retry after a failed call acceptance attempt. [Primary source](https://developers.openai.com/api/docs/guides/voice-sip)
- After accepting a call, the Go example requests an audio greeting that thanks the caller and asks how it can help. [Primary source](https://developers.openai.com/api/docs/guides/voice-sip)
