---
type: document
title: "Executor (Java Platform SE 8 )"
resource: https://docs.oracle.com/javase/8/docs/api/java/util/concurrent/Executor.html
description: Findings from the retrieved public document.
source_sha256: 4558098a7efd3b4a72e3ac7fe5699f7426425a0802b7cc4f508b713bf615b7af
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Java's Executor interface separates Runnable task submission from decisions about thread use and scheduling. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/util/concurrent/Executor.html)
- Actions in the submitting thread before it submits a Runnable to an Executor happen-before the task begins executing. [Primary source](https://docs.oracle.com/javase/8/docs/api/java/util/concurrent/Executor.html)
