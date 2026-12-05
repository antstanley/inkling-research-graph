---
type: document
title: "lib.rs - source"
resource: https://docs.rs/regex/latest/src/regex/lib.rs.html
description: Findings from the retrieved public document.
source_sha256: ef557813239e5ab9fb9ff5be6e890311004c39538a5358476499d2b1564a412d
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The Rust regex crate provides functions for finding regular expression matches in strings. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)
- The documentation states that worst-case search time is proportional to the product of the regex size and the input string size. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)

## Extracted text segment 2

- Rust's RegexSet checks multiple regular expressions for matches in one scan of the input. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)
- Rust's regex library reports match positions as byte offsets, which allow direct indexing and slicing of the input. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)

## Extracted text segment 3

- The Rust regex crate exposes its parser and abstract syntax through the separate regex-syntax crate. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)
- Character class intersection, difference, and symmetric difference share the same precedence and are evaluated from left to right. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)

## Extracted text segment 4

- The crate documentation describes regex searches on untrusted text as a design goal and says the engine avoids unbounded backtracking. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)
- The crate documentation says compilation fails when the Thompson NFA exceeds the configured size limit. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)

## Extracted text segment 5

- The regex crate's lazy DFA compiles portions of a regular expression on demand during matching. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)
- The regex crate can use a one-pass DFA to locate capture groups for supported patterns. [Primary source](https://docs.rs/regex/latest/src/regex/lib.rs.html)
