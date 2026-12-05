---
type: document
title: "cpp-httplib/README-sse.md at master · yhirose/cpp-httplib · GitHub"
resource: https://github.com/yhirose/cpp-httplib/blob/master/README-sse.md
description: Findings from the retrieved public document.
source_sha256: 13bce0af99a510a9dfe1c19272a4cb3ea47c87416dae6f2fc71a9e11610f6e9d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The SSE client sends the last event ID it received when reconnecting so the stream can resume. [Primary source](https://github.com/yhirose/cpp-httplib/blob/master/README-sse.md)
- The SSE client resets its consecutive reconnect attempt count after each successful connection. [Primary source](https://github.com/yhirose/cpp-httplib/blob/master/README-sse.md)
