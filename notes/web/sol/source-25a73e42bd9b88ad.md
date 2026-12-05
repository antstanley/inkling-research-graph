---
type: document
title: "Worker: postMessage() method - Web APIs | MDN MDN MDN Mozilla"
resource: https://developer.mozilla.org/en-US/docs/Web/API/Worker/postMessage
description: Findings from the retrieved public document.
source_sha256: f4e7ba654a74cc9bdff29cdf2a61e7f48cf166ebae753c28255c480256dcb5b5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Worker.postMessage delegates to MessagePort.postMessage, which queues a task on the receiving port’s event loop. [Primary source](https://developer.mozilla.org/en-US/docs/Web/API/Worker/postMessage)
- The source’s ArrayBuffer example logs a byte length of zero on the sending side after ownership transfers. [Primary source](https://developer.mozilla.org/en-US/docs/Web/API/Worker/postMessage)
