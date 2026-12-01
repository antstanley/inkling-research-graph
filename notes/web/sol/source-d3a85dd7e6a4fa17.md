---
type: document
title: "Concurrency and async / await - FastAPI"
resource: https://fastapi.tiangolo.com/async/
description: Findings from the retrieved public document.
source_sha256: 8dbf0e7991853241a0d4df8d9d6b5b4c37b34825423547126b180e1b378729a5
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- FastAPI supports both synchronous and asynchronous route handlers within the same application. [Primary source](https://fastapi.tiangolo.com/async/)
- Asynchronous execution lets a program continue other work while it waits for an I/O operation to finish. [Primary source](https://fastapi.tiangolo.com/async/)

## Extracted text segment 2

- Starlette and FastAPI use AnyIO to support both Python’s standard asyncio library and Trio. [Primary source](https://fastapi.tiangolo.com/async/)
- FastAPI runs synchronous route handlers in a thread pool and awaits their results. [Primary source](https://fastapi.tiangolo.com/async/)
