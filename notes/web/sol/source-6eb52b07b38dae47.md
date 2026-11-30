---
type: document
title: "Built-in Types — Python 3.15.2 documentation"
resource: https://docs.python.org/3/builtins/stdtypes.html
description: Findings from the retrieved public document.
source_sha256: f993dbea217d50b20b400bc27155ec43ae43cf25f8f182ae3b9c5c37d6cc827c
reading_scope: Full extracted publisher body
reviewed_chunks: 15
---

## Extracted text segment 1

- Python evaluates the middle operand of a chained comparison only once. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- Python floor division rounds the quotient toward negative infinity. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 2

- Python’s int.from_bytes interprets signed byte sequences using two’s complement. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- Python’s float.as_integer_ratio returns two integers whose quotient equals the original finite float exactly. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 3

- When a suspended Python generator resumes through send(), the supplied value becomes the result of the yield expression where it paused. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- The Python documentation states that building an immutable sequence through repeated concatenation takes quadratic time in the total sequence length. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 4

- Python's list sort is stable, so elements that compare equal retain their original relative order. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- A Python range stores its start, stop, and step and computes individual values and subranges on demand, so its memory use stays constant with respect to the number of values it represents. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 5

- Python represents text with str objects that store Unicode code points in an immutable sequence. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- Python's casefold method supports case-insensitive matching by returning a case-folded copy of the string. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 6

- Python’s str.join inserts the string it is called on between adjacent strings from the iterable. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- By default, Python’s str.split treats each run of consecutive whitespace as one separator. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 7

- Python's str.splitlines returns a list of lines by splitting the string at recognized line boundaries. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- Python's str.strip treats the chars argument as a set of characters to remove from both ends of the string. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 8

- Python's memoryview uses the buffer protocol to access another binary object's memory without copying its data. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- Python's bytes.fromhex decodes pairs of hexadecimal digits into bytes and skips ASCII whitespace. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 9

- For bytes and bytearray, find returns the first matching index within the selected slice, or -1 if the subsequence is absent. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- For bytes and bytearray, split can treat a sequence of several bytes as one delimiter. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 10

- When called without a separator, bytes.split treats each run of ASCII whitespace as a single separator. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- The expandtabs method for bytes and bytearray replaces each ASCII tab with enough spaces to reach the next tab stop. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 11

- In Python bytes formatting, a parenthesized mapping key selects the value to format. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- A Python memoryview gives code direct access to the underlying data of an object that supports the buffer protocol. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 12

- A Python set stores unique hashable elements in an unordered collection. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- Python dictionaries preserve the order in which keys are inserted, a guarantee introduced in Python 3.7. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 13

- Python dictionaries preserve insertion order when iterating over keys and values. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- Python dictionary views reflect changes to the underlying dictionary as it is updated. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 14

- Python discards the type arguments of a parameterized generic when it creates an instance. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- Calling a bound method automatically passes the instance as the self argument. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)

## Extracted text segment 15

- CPython limits conversions between integers and strings in decimal and other non-power-of-two bases to mitigate denial-of-service attacks. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
- CPython's integer-string conversion limit defaults to 4,300 digits. [Primary source](https://docs.python.org/3/builtins/stdtypes.html)
