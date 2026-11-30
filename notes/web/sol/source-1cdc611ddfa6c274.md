---
type: document
title: "WebRTC | OpenAI API"
resource: https://developers.openai.com/api/docs/guides/voice-webrtc
description: Findings from the retrieved public document.
source_sha256: 3ac37d1fb4b4296cdb25aa06a383ff9a6680abcbaa1f48c709b7ad240d74a450
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- In the GPT-Live browser example, a WebRTC data channel carries JSON events for transcripts, session updates, and delegated work. [Primary source](https://developers.openai.com/api/docs/guides/voice-webrtc)
- The guide states that default WebRTC initialization bills 15 seconds of voice duration and credits that amount against duration charges once the session starts running. [Primary source](https://developers.openai.com/api/docs/guides/voice-webrtc)

## Extracted text segment 2

- The Realtime API uses WebRTC media tracks to carry microphone audio and generated speech. [Primary source](https://developers.openai.com/api/docs/guides/voice-webrtc)
- In the unified interface, the application server submits the browser's SDP and the session configuration to the Realtime API in a multipart form. [Primary source](https://developers.openai.com/api/docs/guides/voice-webrtc)

## Extracted text segment 3

- In the unified WebRTC flow, the browser sends its SDP offer to the application server in a POST request. [Primary source](https://developers.openai.com/api/docs/guides/voice-webrtc)
- In the ephemeral token flow, the browser uses a short-lived key to authenticate a WebRTC session directly with the OpenAI Realtime API. [Primary source](https://developers.openai.com/api/docs/guides/voice-webrtc)

## Extracted text segment 4

- The Realtime API associates the safety identifier supplied by the server with the ephemeral token it issues. [Primary source](https://developers.openai.com/api/docs/guides/voice-webrtc)
- A WebRTC client can send and receive Realtime API events over the peer connection’s data channel. [Primary source](https://developers.openai.com/api/docs/guides/voice-webrtc)
