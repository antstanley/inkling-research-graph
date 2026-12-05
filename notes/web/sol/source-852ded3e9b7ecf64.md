---
type: document
title: "importlib — The implementation of import — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/importlib.html
description: Findings from the retrieved public document.
source_sha256: 11102edfb8d5b54e0da4438664dc1c775a1e641efe45902e1d79eef85f13fda4
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The importlib package implements the import statement in Python so the implementation can run on any Python interpreter. [Primary source](https://docs.python.org/3/library/importlib.html)
- Reloading a Python module recompiles its code and reruns its top-level code. [Primary source](https://docs.python.org/3/library/importlib.html)

## Extracted text segment 2

- Python's InspectLoader.get_source returns module source as text with normalized line endings. [Primary source](https://docs.python.org/3/library/importlib.html)
- Python's FileFinder caches directory contents and uses stat calls during each module search to check whether the cache is current. [Primary source](https://docs.python.org/3/library/importlib.html)

## Extracted text segment 3

- Python’s ExtensionFileLoader requires extension modules to use multi-phase initialization for imports in subinterpreters as of Python 3.12. [Primary source](https://docs.python.org/3/library/importlib.html)
- Python typically exposes a module’s import-system state through a ModuleSpec object stored in the module’s __spec__ attribute. [Primary source](https://docs.python.org/3/library/importlib.html)

## Extracted text segment 4

- A hash-based Python bytecode file stores a hash of the corresponding source file’s contents in its header. [Primary source](https://docs.python.org/3/library/importlib.html)
- Python’s importlib.util.LazyLoader defers running the module’s loader until an attribute of the module is accessed. [Primary source](https://docs.python.org/3/library/importlib.html)
