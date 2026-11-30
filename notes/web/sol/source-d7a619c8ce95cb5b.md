---
type: document
title: "Split in regex - Rust"
resource: https://docs.rs/regex/latest/regex/struct.Split.html
description: Findings from the retrieved public document.
source_sha256: 8e2d59a023cc3b9ce122abae9938debdbc8a785ae8c65628b676c21b961eaf9c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Regex::split creates a Split iterator that yields substrings using regular expression matches as delimiters. [Primary source](https://docs.rs/regex/latest/regex/struct.Split.html)
- The documentation gives O(m * n^2) as the worst-case time for a full traversal because the iterator can perform multiple searches. [Primary source](https://docs.rs/regex/latest/regex/struct.Split.html)

## Extracted text segment 2

- Iterator partial comparison uses lexicographic order and stops as soon as it can determine the ordering. [Primary source](https://docs.rs/regex/latest/regex/struct.Split.html)
- The is_sorted_by_key method checks whether an iterator's elements are sorted by the keys produced by a supplied function. [Primary source](https://docs.rs/regex/latest/regex/struct.Split.html)
