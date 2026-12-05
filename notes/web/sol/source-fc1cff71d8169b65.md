---
type: document
title: "cpp-httplib/README-websocket.md at master · yhirose/cpp-httplib · GitHub"
resource: https://github.com/yhirose/cpp-httplib/blob/master/README-websocket.md
description: Findings from the retrieved public document.
source_sha256: 3d6754abc2edf930d13d4cf5e22dc7e4268593216890b7f4b180242d7535062c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The blocking C++11 WebSocket library targets small to midsize workloads. [Primary source](https://github.com/yhirose/cpp-httplib/blob/master/README-websocket.md)
- When an explicitly configured read timeout expires, the WebSocket connection stays open and the next read resumes any partially received message. [Primary source](https://github.com/yhirose/cpp-httplib/blob/master/README-websocket.md)

## Extracted text segment 2

- Each WebSocket connection occupies one thread in the pool shared with HTTP requests for the lifetime of the connection. [Primary source](https://github.com/yhirose/cpp-httplib/blob/master/README-websocket.md)
- WebSocket servers and clients can change the automatic ping interval at runtime. [Primary source](https://github.com/yhirose/cpp-httplib/blob/master/README-websocket.md)
