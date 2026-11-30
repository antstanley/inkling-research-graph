---
type: document
title: "RegexSetBuilder in regex - Rust"
resource: https://docs.rs/regex/latest/regex/struct.RegexSetBuilder.html
description: Findings from the retrieved public document.
source_sha256: 3deed8146595adbca6ce5c49243e250201a49d4d05f8bee8ce84bc4320c085bc
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- RegexSetBuilder compiles the supplied patterns using the builder’s settings and returns an error if a pattern is invalid or a configured size limit is exceeded. [Primary source](https://docs.rs/regex/latest/regex/struct.RegexSetBuilder.html)
- RegexSetBuilder uses Unicode code points as the basic matching unit in Unicode mode and individual bytes when that mode is disabled. [Primary source](https://docs.rs/regex/latest/regex/struct.RegexSetBuilder.html)

## Extracted text segment 2

- The library switches to a different regex engine if the lazy DFA's cache resets too often. [Primary source](https://docs.rs/regex/latest/regex/struct.RegexSetBuilder.html)
- The parser's nesting limit caps the depth of the abstract syntax tree and is checked after the entire tree is parsed. [Primary source](https://docs.rs/regex/latest/regex/struct.RegexSetBuilder.html)
