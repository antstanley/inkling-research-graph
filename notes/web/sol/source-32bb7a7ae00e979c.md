---
type: document
title: "typing — Support for type hints — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/typing.html
description: Findings from the retrieved public document.
source_sha256: fc86e2c31ec1bd4d406b8e5811540243d8589f7575ae0e6585cec90e40831712
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- Python type aliases simplify complex signatures by giving an existing type expression a name that static type checkers treat as equivalent to the original. [Primary source](https://docs.python.org/3/library/typing.html)
- Python’s tuple annotations can specify a different type for each position in a fixed-length tuple. [Primary source](https://docs.python.org/3/library/typing.html)

## Extracted text segment 2

- Python generator annotations specify the types of values yielded, values sent in, and the final return value. [Primary source](https://docs.python.org/3/library/typing.html)
- With structural subtyping, a static type checker can recognize a class as satisfying a protocol based on its methods even when the class declares no base classes. [Primary source](https://docs.python.org/3/library/typing.html)

## Extracted text segment 3

- Python's Self annotation lets type checkers infer the subclass type when an inherited method returns the instance it was called on. [Primary source](https://docs.python.org/3/library/typing.html)
- Concatenate works with Callable and ParamSpec to describe higher-order functions that change another callable's parameter list. [Primary source](https://docs.python.org/3/library/typing.html)

## Extracted text segment 4

- Python's Annotated attaches context-specific metadata to a type annotation while allowing static type checkers to check the underlying type. [Primary source](https://docs.python.org/3/library/typing.html)
- By default, Python's get_type_hints() removes annotation metadata. Setting include_extras=True preserves it. [Primary source](https://docs.python.org/3/library/typing.html)

## Extracted text segment 5

- Python's TypeVarTuple lets a generic accept an arbitrary number of type arguments. [Primary source](https://docs.python.org/3/library/typing.html)
- Python's ParamSpec lets a decorator preserve the parameter types of the callable it wraps. [Primary source](https://docs.python.org/3/library/typing.html)

## Extracted text segment 6

- ParamSpec captures a callable’s positional and keyword parameters and exposes them separately through P.args and P.kwargs. [Primary source](https://docs.python.org/3/library/typing.html)
- Python’s @runtime_checkable decorator enables runtime protocol checks that test whether required members exist, regardless of their type signatures. [Primary source](https://docs.python.org/3/library/typing.html)

## Extracted text segment 7

- TypedDict lets static type checkers enforce which keys a dictionary expects and what type of value each key accepts. [Primary source](https://docs.python.org/3/library/typing.html)
- Python's typing.cast tells the type checker to treat a value as the specified type and returns the original value at runtime. [Primary source](https://docs.python.org/3/library/typing.html)

## Extracted text segment 8

- The dataclass_transform decorator tells static type checkers that the decorated class, metaclass, or decorator function provides dataclass-like behavior. [Primary source](https://docs.python.org/3/library/typing.html)
- Python 3.11 introduced get_overloads(), which returns the registered overload definitions for a function at runtime. [Primary source](https://docs.python.org/3/library/typing.html)

## Extracted text segment 9

- Python's typing.get_protocol_members returns the set of names defined by a protocol. [Primary source](https://docs.python.org/3/library/typing.html)
- Static type checkers treat typing.TYPE_CHECKING as true, while its runtime value is false. [Primary source](https://docs.python.org/3/library/typing.html)

## Extracted text segment 10

- Python 3.13 added a default for the send type parameter of typing.AsyncGenerator. [Primary source](https://docs.python.org/3/library/typing.html)
- Python 3.10 added support for ParamSpec and Concatenate in Callable annotations. [Primary source](https://docs.python.org/3/library/typing.html)
