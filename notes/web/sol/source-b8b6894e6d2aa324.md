---
type: document
title: "SharedWorkerGlobalScope: close() method - Web APIs | MDN MDN MDN Mozilla"
resource: https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/close
description: Findings from the retrieved public document.
source_sha256: 23c70141d8a6a5f59eb74eb925e1a1ff97998c676c55a709eb51f6807d7692a2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The SharedWorkerGlobalScope close() method discards tasks queued in the scope’s event loop, effectively closing that scope. [Primary source](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/close)
- Inside the worker’s own scope, close() and self.close() are equivalent. [Primary source](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/close)
