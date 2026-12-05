---
type: document
title: "RegexBuilder in regex - Rust"
resource: https://docs.rs/regex/latest/regex/struct.RegexBuilder.html
description: Findings from the retrieved public document.
source_sha256: 8799677fa367db4966bbd1f846f0b4e35da2106c03e80d3fbf04b89a63dace49
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- RegexBuilder lets callers set matching flags, choose a line terminator, and limit the size of the compiled regular expression. [Primary source](https://docs.rs/regex/latest/regex/struct.RegexBuilder.html)
- Unicode mode uses a single code point as the basic unit of matching. Disabling it changes that unit to a single byte. [Primary source](https://docs.rs/regex/latest/regex/struct.RegexBuilder.html)

## Extracted text segment 2

- RegexBuilder rejects compilation when the compiled regex would exceed the configured approximate size limit in bytes. [Primary source](https://docs.rs/regex/latest/regex/struct.RegexBuilder.html)
- The lazy DFA clears its transition cache when it fills and switches to another regex engine after too many resets. [Primary source](https://docs.rs/regex/latest/regex/struct.RegexBuilder.html)
