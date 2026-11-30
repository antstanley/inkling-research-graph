---
type: document
title: "4. Built-in Types — Python 3.6.15 documentation"
resource: https://docs.python.org/3.6/library/stdtypes.html
description: Findings from the retrieved public document.
source_sha256: d33c6556904847548503536697a8816fe1c6765a53c6930e14ee1dae1f1e1832
reading_scope: Full extracted publisher body
reviewed_chunks: 11
---

## Extracted text segment 1

- The documentation covers the standard types built into the Python interpreter. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- Python models integer bitwise operations using two’s complement with infinitely many sign bits. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 2

- Python’s float.hex() and float.fromhex() convert between floats and hexadecimal strings, which can represent finite floating-point values exactly. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- Python repeats a sequence by reusing references to its elements, so mutating a shared element affects every repeated position that refers to it. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 3

- Python's list sort preserves the original order of elements that compare equal. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- A Python range computes elements on demand, so its memory use stays constant as the number of represented elements grows. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 4

- Python's str.casefold method removes case distinctions for caseless matching, converting the German lowercase letter ß to ss. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- Python's str.expandtabs method replaces tabs with enough spaces to reach the next tab stop, based on the current column and configured tab size. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 5

- Python's str.split treats each run of consecutive whitespace as a single separator when sep is omitted or set to None. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- Python's memoryview uses the buffer protocol to access another binary object's memory without copying it. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 6

- Python’s bytes.fromhex method decodes a string using two hexadecimal digits per output byte and skips ASCII whitespace. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- Python’s bytearray type supports mutable sequence operations, allowing its contents to be changed after creation. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 7

- With no separator specified, split treats each run of consecutive ASCII whitespace as a single separator for bytes and bytearray objects. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- For bytes and bytearray objects with a leading sign, zfill inserts ASCII zero padding immediately after the sign. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 8

- When Python formats bytes with a mapping, each parenthesized key selects the value for its conversion. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- A Python memoryview gives code access to an object's data without copying it when the object supports the buffer protocol. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 9

- Python's memoryview itemsize attribute reports how many bytes each element occupies. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- A Python set stores unique, hashable elements without recording their insertion order. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 10

- Python dictionary views for keys, values, and items reflect changes to the underlying dictionary. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- A Python context manager can suppress an exception raised in a with block by returning a truthy value from its __exit__ method. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)

## Extracted text segment 11

- A metaclass can override the mro method to customize method resolution order. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
- Each class stores weak references to its direct subclasses. [Primary source](https://docs.python.org/3.6/library/stdtypes.html)
