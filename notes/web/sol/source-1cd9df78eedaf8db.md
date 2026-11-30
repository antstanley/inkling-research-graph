---
type: document
title: "functools — Higher-order functions and operations on callable objects — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/functools.html
description: Findings from the retrieved public document.
source_sha256: dce22cf451b320f67e3f20f6530289a792b7852736d530619c6b9a602219d6c2
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Python’s functools.cache uses a dictionary keyed by function arguments to store results without a size limit. [Primary source](https://docs.python.org/3/library/functools.html)
- Deleting an attribute stored by functools.cached_property lets the getter compute a fresh value on the next lookup. [Primary source](https://docs.python.org/3/library/functools.html)

## Extracted text segment 2

- Python’s functools.reduce applies a two-argument function from left to right, combining an accumulated value with each successive item to produce one result. [Primary source](https://docs.python.org/3/library/functools.html)
- Python’s functools.singledispatch selects an implementation based on the runtime type of the first argument. [Primary source](https://docs.python.org/3/library/functools.html)

## Extracted text segment 3

- The decorator factory preserves the original function’s name and docstring on the wrapper. [Primary source](https://docs.python.org/3/library/functools.html)
- A partial object prepends its stored positional arguments to the positional arguments supplied when it is called. [Primary source](https://docs.python.org/3/library/functools.html)
