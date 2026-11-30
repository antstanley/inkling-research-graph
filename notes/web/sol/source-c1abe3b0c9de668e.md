---
type: document
title: "1. Command line and environment — Python 3.15.2 documentation"
resource: https://docs.python.org/3/using/cmdline.html
description: Findings from the retrieved public document.
source_sha256: 1d0e3e7c8d1c1b3661e21bae8bf7960ec0d2f0a2da746e70e6a5258b8eaeec8c
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- CPython reads configuration settings from command-line arguments and the environment. [Primary source](https://docs.python.org/3/using/cmdline.html)
- Python’s -m option finds a module through the standard import mechanism and runs it as a script. [Primary source](https://docs.python.org/3/using/cmdline.html)

## Extracted text segment 2

- When a Python warning matches several -W options, the interpreter applies the action from the last matching option. [Primary source](https://docs.python.org/3/using/cmdline.html)
- CPython's import timing output reports cumulative time including nested imports and self time excluding them. [Primary source](https://docs.python.org/3/using/cmdline.html)

## Extracted text segment 3

- An integer PYTHONHASHSEED can make Python hash values repeatable across processes, supporting interpreter self-tests. [Primary source](https://docs.python.org/3/using/cmdline.html)
- In Python 3.14, setting PYTHONPROFILEIMPORTTIME to 2 also reports imports of modules that are already loaded. [Primary source](https://docs.python.org/3/using/cmdline.html)

## Extracted text segment 4

- PYTHON_CPU_COUNT lets a positive integer override the values returned by os.cpu_count() and os.process_cpu_count(). [Primary source](https://docs.python.org/3/using/cmdline.html)
- When PYTHON_CONTEXT_AWARE_WARNINGS is set to 1, warnings.catch_warnings stores its filter state in a ContextVar. [Primary source](https://docs.python.org/3/using/cmdline.html)
