---
type: document
title: "SetMatchesIntoIter in regex - Rust"
resource: https://docs.rs/regex/latest/regex/struct.SetMatchesIntoIter.html
description: Findings from the retrieved public document.
source_sha256: 16c68cba51d5407fe4c63d8c29e8c8cc59293c58b93589907b4c8ed3886ee7f8
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- SetMatchesIntoIter yields matching regex indices in ascending order, using the positions assigned when the regex set was built. [Primary source](https://docs.rs/regex/latest/regex/struct.SetMatchesIntoIter.html)
- Calling SetMatches::into_iter through the IntoIterator trait creates the owned match iterator. [Primary source](https://docs.rs/regex/latest/regex/struct.SetMatchesIntoIter.html)

## Extracted text segment 2

- Rust’s unzip method splits a sequence of pairs into two containers, one for each position in the pairs. [Primary source](https://docs.rs/regex/latest/regex/struct.SetMatchesIntoIter.html)
- Rust’s partial_cmp compares iterators lexicographically and stops as soon as it can determine their order. [Primary source](https://docs.rs/regex/latest/regex/struct.SetMatchesIntoIter.html)
