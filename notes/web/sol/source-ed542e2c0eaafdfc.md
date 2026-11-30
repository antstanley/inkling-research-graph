---
type: document
title: "Matches in regex - Rust"
resource: https://docs.rs/regex/latest/regex/struct.Matches.html
description: Findings from the retrieved public document.
source_sha256: d067cfe583d38b78b3181e9db89fdcc04070a1b950323aeaf5fa67c2404b279f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Regex::find_iter returns a Matches iterator that yields a Match value for each non-overlapping match in the input. [Primary source](https://docs.rs/regex/latest/regex/struct.Matches.html)
- The documentation gives O(m * n^2) as the worst-case time complexity for full iteration because the iterator can perform multiple searches. [Primary source](https://docs.rs/regex/latest/regex/struct.Matches.html)

## Extracted text segment 2

- Lexicographic comparison of partially ordered iterator elements stops as soon as it can determine the order. [Primary source](https://docs.rs/regex/latest/regex/struct.Matches.html)
- The is_sorted_by_key method checks whether iterator elements are sorted by keys produced by a supplied function. [Primary source](https://docs.rs/regex/latest/regex/struct.Matches.html)
