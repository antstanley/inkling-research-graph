---
type: document
title: "Regex in regex::bytes - Rust"
resource: https://docs.rs/regex/latest/regex/bytes/struct.Regex.html
description: Findings from the retrieved public document.
source_sha256: 9a81af4c73026eb6309a49f40fa0cb0f02485db4e05b63aa6d88370dbab7dc53
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- A compiled byte regex can be reused to search, split, or replace parts of an input. [Primary source](https://docs.rs/regex/latest/regex/bytes/struct.Regex.html)
- The byte regex find method returns the first match, with access to its byte offsets and matched bytes. [Primary source](https://docs.rs/regex/latest/regex/bytes/struct.Regex.html)

## Extracted text segment 2

- When a byte regex can match the empty string, split yields a boundary at every byte position, including positions inside multibyte UTF-8 characters. [Primary source](https://docs.rs/regex/latest/regex/bytes/struct.Regex.html)
- The byte regex replace_all method applies the supplied replacement to every non-overlapping match in the input. [Primary source](https://docs.rs/regex/latest/regex/bytes/struct.Regex.html)

## Extracted text segment 3

- Setting the replacement limit to zero replaces every non-overlapping match. [Primary source](https://docs.rs/regex/latest/regex/bytes/struct.Regex.html)
- The shortest_match method reports the byte offset where the regex engine first determines that a match has occurred. [Primary source](https://docs.rs/regex/latest/regex/bytes/struct.Regex.html)

## Extracted text segment 4

- The Regex conversion from an owned String attempts to parse its contents as a regular expression. [Primary source](https://docs.rs/regex/latest/regex/bytes/struct.Regex.html)
- The ToOwned implementation creates owned data from a borrowed value, typically by cloning it. [Primary source](https://docs.rs/regex/latest/regex/bytes/struct.Regex.html)
