---
type: document
title: "Regex in regex - Rust"
resource: https://docs.rs/regex/latest/regex/struct.Regex.html
description: Findings from the retrieved public document.
source_sha256: ccd3c865812fb5019af9f927ae8950edca10527223f454e4c487e96a16c4eba9
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Rust's Regex API reports match positions as byte offsets aligned to Unicode code point boundaries. [Primary source](https://docs.rs/regex/latest/regex/struct.Regex.html)
- Capture group zero represents the entire match and is present whenever the regex matches. [Primary source](https://docs.rs/regex/latest/regex/struct.Regex.html)

## Extracted text segment 2

- By default, splitting a string with an empty regex produces a split at each UTF-8 character boundary, including both ends of the input. [Primary source](https://docs.rs/regex/latest/regex/struct.Regex.html)
- Rust’s Regex::replace_all applies the supplied replacement to every non-overlapping match in the input. [Primary source](https://docs.rs/regex/latest/regex/struct.Regex.html)

## Extracted text segment 3

- When shortest_match_at finds a match, it reports the offset from the beginning of the original haystack. [Primary source](https://docs.rs/regex/latest/regex/struct.Regex.html)
- The captures_read method writes capture groups’ byte offsets into storage that callers can reuse across searches. [Primary source](https://docs.rs/regex/latest/regex/struct.Regex.html)

## Extracted text segment 4

- The documented operation creates owned data from borrowed data, typically by cloning it. [Primary source](https://docs.rs/regex/latest/regex/struct.Regex.html)
- The conversion API defines the error type returned when a conversion fails. [Primary source](https://docs.rs/regex/latest/regex/struct.Regex.html)
