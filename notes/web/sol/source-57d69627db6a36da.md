---
type: document
title: "SplitN in regex - Rust"
resource: https://docs.rs/regex/latest/regex/struct.SplitN.html
description: Findings from the retrieved public document.
source_sha256: d876fa659a549e201b9e8ffba3dba69e06b58563c4d4fdea93a7e22b472c8d2a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- SplitN yields at most N substrings separated by regular expression matches. [Primary source](https://docs.rs/regex/latest/regex/struct.SplitN.html)
- The documentation gives O(m * n^2) as the worst-case time for full iteration because SplitN can perform multiple searches. [Primary source](https://docs.rs/regex/latest/regex/struct.SplitN.html)

## Extracted text segment 2

- Lexicographic partial comparison of two iterators stops as soon as their order is determined. [Primary source](https://docs.rs/regex/latest/regex/struct.SplitN.html)
- The iterator sortedness check can use a key extraction function to determine the order of elements. [Primary source](https://docs.rs/regex/latest/regex/struct.SplitN.html)
