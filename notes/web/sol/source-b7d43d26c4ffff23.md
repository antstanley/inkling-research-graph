---
type: document
title: "Glossary — Python 3.15.2 documentation"
resource: https://docs.python.org/3/glossary.html
description: Findings from the retrieved public document.
source_sha256: 31de81428e0ea39bc4c8bad14918d0be1eb2390e45239c671103aaf4823fadfa
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- Python asynchronous generators preserve their execution state at each yield and resume from that point when advanced again. [Primary source](https://docs.python.org/3/glossary.html)
- CPython caches compiled bytecode in .pyc files so it can skip recompiling the source on a later run. [Primary source](https://docs.python.org/3/glossary.html)

## Extracted text segment 2

- Python uses context variables primarily to keep the state of concurrent asynchronous tasks separate. [Primary source](https://docs.python.org/3/glossary.html)
- Python’s cyclic garbage collector reclaims memory by identifying groups of objects that reference each other but have no references from outside the group, then breaking their reference cycles. [Primary source](https://docs.python.org/3/glossary.html)

## Extracted text segment 3

- A Python generator preserves its execution state when it yields and continues from the same point when resumed. [Primary source](https://docs.python.org/3/glossary.html)
- Python validates a hash-based bytecode cache using a hash of the corresponding source file. [Primary source](https://docs.python.org/3/glossary.html)

## Extracted text segment 4

- In free-threaded Python, lock-free reads of dictionaries and lists can see intermediate states during updates that take multiple steps. [Primary source](https://docs.python.org/3/glossary.html)
- A Python namespace package lets separately installable packages share a parent package. [Primary source](https://docs.python.org/3/glossary.html)

## Extracted text segment 5

- Single dispatch selects a generic function’s implementation using the type of one argument. [Primary source](https://docs.python.org/3/glossary.html)
- Python’s threading.RLock lets the thread that holds the lock acquire it again without blocking. [Primary source](https://docs.python.org/3/glossary.html)

## Extracted text segment 6

- Python type hints specify expected types and help static type checkers and IDEs analyze code. [Primary source](https://docs.python.org/3/glossary.html)
- Python’s virtual machine runs the bytecode produced by the bytecode compiler. [Primary source](https://docs.python.org/3/glossary.html)
