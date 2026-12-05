---
type: document
title: "enum — Support for enumerations — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/enum.html
description: Findings from the retrieved public document.
source_sha256: 7413fa5c07233de263ffaf7dc9580361ddd027f0d58bee6ace8df21936a7b719
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Iterating over a Python enumeration yields its canonical members in the order they were defined. [Primary source](https://docs.python.org/3/library/enum.html)
- An enumeration’s __members__ mapping includes every member name, including aliases. [Primary source](https://docs.python.org/3/library/enum.html)

## Extracted text segment 2

- Python's StrEnum uses the lowercase form of a member's name as its automatically assigned value. [Primary source](https://docs.python.org/3/library/enum.html)
- FlagBoundary determines how Flag and its subclasses handle values outside the valid range. [Primary source](https://docs.python.org/3/library/enum.html)

## Extracted text segment 3

- Python's IntEnum, StrEnum, and IntFlag are designed to replace existing integer or string values. [Primary source](https://docs.python.org/3/library/enum.html)
- For these enum types, string conversion and formatting use the member's value. [Primary source](https://docs.python.org/3/library/enum.html)
