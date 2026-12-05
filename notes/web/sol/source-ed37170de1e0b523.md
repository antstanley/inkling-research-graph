---
type: document
title: "3. Data model — Python 3.15.2 documentation"
resource: https://docs.python.org/3/reference/datamodel.html
description: Findings from the retrieved public document.
source_sha256: 7c2d88df68013c6d670bcc482e64808c2c366e5899f0749a2d39fc00a9bb2c83
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- In Python, an object's type determines which operations it supports and which values it can hold. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- CPython uses reference counting with optional delayed detection of unreachable reference cycles. [Primary source](https://docs.python.org/3/reference/datamodel.html)

## Extracted text segment 2

- Python dictionaries iterate over keys in the order those keys were inserted. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- A Python frozendict can be hashed when every key and every value is hashable. [Primary source](https://docs.python.org/3/reference/datamodel.html)

## Extracted text segment 3

- Python’s import machinery initializes a module’s import-related attributes from its spec before the loader executes the module. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- Python uses the C3 method resolution order to search base classes when an attribute is absent from the class’s own namespace. [Primary source](https://docs.python.org/3/reference/datamodel.html)

## Extracted text segment 4

- Closing a Python file object flushes its buffers and closes the underlying file. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- Python code objects hold executable bytecode produced by compiling Python source. [Primary source](https://docs.python.org/3/reference/datamodel.html)

## Extracted text segment 5

- Python classes can customize how arithmetic and subscripting work on their instances by defining special methods. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- Python requires objects that compare equal to have the same hash value. [Primary source](https://docs.python.org/3/reference/datamodel.html)

## Extracted text segment 6

- Python falls back to the length method for truth testing when a class defines it in place of the boolean method. A nonzero length makes the instance truthy. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- Python uses a class instance’s __getattr__ method as a fallback when normal attribute lookup raises AttributeError. [Primary source](https://docs.python.org/3/reference/datamodel.html)

## Extracted text segment 7

- Python implements __slots__ by creating a class-level descriptor for each declared slot. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- When type.__new__ creates a class, it calls each collected __set_name__ hook with the new class and the attribute's assigned name. [Primary source](https://docs.python.org/3/reference/datamodel.html)

## Extracted text segment 8

- Python’s __class_getitem__ method lets standard-library generic classes accept type arguments at runtime for type hints. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- If an object has no __bool__ method, Python treats it as false when its __len__ method returns zero. [Primary source](https://docs.python.org/3/reference/datamodel.html)

## Extracted text segment 9

- Python falls back to ordinary arithmetic methods for augmented assignment when the in-place method is missing or returns NotImplemented. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- Python binds the value returned by a context manager’s __enter__ method to the targets in the with statement’s as clause, when present. [Primary source](https://docs.python.org/3/reference/datamodel.html)

## Extracted text segment 10

- When a coroutine returns, its await iterator raises StopIteration with the coroutine’s return value in the exception’s value attribute. [Primary source](https://docs.python.org/3/reference/datamodel.html)
- Starting with Python 3.7, __aiter__ must return an asynchronous iterator directly. [Primary source](https://docs.python.org/3/reference/datamodel.html)
