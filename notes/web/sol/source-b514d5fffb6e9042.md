---
type: document
title: "SMS - OpenClaw"
resource: https://docs.openclaw.ai/channels/sms
description: Findings from the retrieved public document.
source_sha256: 175f18a28632d66d66532cb1391d0b46724d078b24435fbea8f190a1639c589f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- OpenClaw’s SMS plugin supports direct messages with SMS text and MMS attachments. [Primary source](https://docs.openclaw.ai/channels/sms)
- The OpenClaw Gateway checks Twilio request signatures by default. [Primary source](https://docs.openclaw.ai/channels/sms)

## Extracted text segment 2

- OpenClaw temporarily stores outbound attachments in SQLite and gives Twilio a tokenized HTTPS URL to retrieve them. [Primary source](https://docs.openclaw.ai/channels/sms)
- OpenClaw applies Twilio delivery callbacks to the existing SQLite record for each outbound message. [Primary source](https://docs.openclaw.ai/channels/sms)
