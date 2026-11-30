---
type: document
title: "regex_lite - Rust"
resource: https://docs.rs/regex-lite/latest/regex_lite/
description: Findings from the retrieved public document.
source_sha256: 6c42bc92f9a336aa847767d3140069ab36c56c10096f2ae1c17f0085d0bff9a8
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The documentation describes regex-lite as a Rust regex engine that prioritizes smaller binaries and shorter compile times. [Primary source](https://docs.rs/regex-lite/latest/regex_lite/)
- Captures::extract checks that the number of matching capture groups equals the requested count and returns their substrings in a fixed-size array. [Primary source](https://docs.rs/regex-lite/latest/regex_lite/)

## Extracted text segment 2

- The regex-lite crate is designed to reduce binary size and Rust compilation time at the cost of search speed and some features. [Primary source](https://docs.rs/regex-lite/latest/regex_lite/)
- In regex-lite, when multiple alternatives match at the same position, the engine prefers the one listed first. [Primary source](https://docs.rs/regex-lite/latest/regex_lite/)

## Extracted text segment 3

- The crate enforces its configurable size limit when compiling the intermediate representation into a Thompson NFA, where counted repetitions are expanded. [Primary source](https://docs.rs/regex-lite/latest/regex_lite/)
- The documentation gives a worst-case search time of O(m * n) for finding a single match, where m is proportional to the expanded regex size and n is proportional to the input length in bytes. [Primary source](https://docs.rs/regex-lite/latest/regex_lite/)
