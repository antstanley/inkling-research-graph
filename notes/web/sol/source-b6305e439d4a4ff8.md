---
type: document
title: "contextlib — Utilities for with-statement contexts — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/contextlib.html
description: Findings from the retrieved public document.
source_sha256: 7a4971e77bdd6b767c9f3f8ac9b003106e070cdbb5a27b6a7cfb97680a26682e
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The contextlib module provides helpers for common tasks involving Python’s with statement. [Primary source](https://docs.python.org/3/library/contextlib.html)
- A generator used with the contextmanager decorator must yield exactly one value. [Primary source](https://docs.python.org/3/library/contextlib.html)

## Extracted text segment 2

- When an ExitStack closes, it runs its cleanup callbacks in the opposite order from how they were registered. [Primary source](https://docs.python.org/3/library/contextlib.html)
- AsyncExitStack can manage synchronous and asynchronous context managers together and run coroutines for cleanup. [Primary source](https://docs.python.org/3/library/contextlib.html)

## Extracted text segment 3

- ContextDecorator lets a single context manager definition support both with statements and function decoration. [Primary source](https://docs.python.org/3/library/contextlib.html)
- When the same ExitStack instance is used in nested with statements, exiting the inner statement runs all registered callbacks, including those added by the outer statement. [Primary source](https://docs.python.org/3/library/contextlib.html)
