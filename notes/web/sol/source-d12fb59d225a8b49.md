---
type: document
title: "threading — Thread-based parallelism — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/threading.html
description: Findings from the retrieved public document.
source_sha256: df50d9a28219e53376ee0923ec727d0852a8d5f04f59edaa423fabcbedf763b4
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Python’s threading module lets multiple threads run concurrently within one process and share its memory. [Primary source](https://docs.python.org/3/library/threading.html)
- Starting with Python 3.13, free-threaded builds can disable the global interpreter lock so threads can execute Python code in parallel. [Primary source](https://docs.python.org/3/library/threading.html)

## Extracted text segment 2

- Python's Thread.join() blocks the caller until the target thread finishes or the optional timeout expires. [Primary source](https://docs.python.org/3/library/threading.html)
- A Python reentrant lock lets its owning thread acquire it repeatedly and becomes available to other threads after the final matching release. [Primary source](https://docs.python.org/3/library/threading.html)

## Extracted text segment 3

- A condition variable releases its lock while waiting and reacquires it before returning, whether it was notified or timed out. [Primary source](https://docs.python.org/3/library/threading.html)
- A bounded semaphore raises ValueError if a release would increase its counter above its initial value. [Primary source](https://docs.python.org/3/library/threading.html)

## Extracted text segment 4

- A Python threading barrier blocks each participating thread until all participants have called wait, then releases them together. [Primary source](https://docs.python.org/3/library/threading.html)
- Python’s concurrent_tee gives each derived iterator the full input sequence in order and buffers each value until every derived iterator has consumed it. [Primary source](https://docs.python.org/3/library/threading.html)
